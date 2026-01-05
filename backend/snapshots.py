import io
import base64
from typing import List
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from llm import generate_answer
from youtube_ingest import extract_video_id, fetch_transcript

# Defer heavy PDF/image imports to runtime to avoid import-time failures

router = APIRouter()


class CaptionRequest(BaseModel):
    video_url: str
    timestamp_seconds: float
    ocr_text: str | None = None


class ExportRequest(BaseModel):
    snapshots: List[dict]
    videoUrl: str | None = None


@router.post("/snapshot/caption")
def snapshot_caption(req: CaptionRequest):
    """Generate a short 1-2 line caption for a video timestamp.
    Attempts to fetch transcript (+/-15s) then prompts the LLM for a concise caption.
    """
    video_url = req.video_url
    ts = req.timestamp_seconds
    ocr = req.ocr_text or ""

    try:
        video_id = extract_video_id(video_url)
    except Exception:
        video_id = None

    transcript_snippet = ""
    if video_id:
        try:
            transcript = fetch_transcript(video_id)
            # collect segments within +/-15s
            window = 15
            parts = [seg['text'] for seg in transcript if abs(seg['start'] - ts) <= window]
            transcript_snippet = "\n".join(parts)
        except Exception:
            transcript_snippet = ""

    prompt = f"Summarize the following transcript snippet into a concise 1-2 line academic study caption.\n\nTranscript:\n{transcript_snippet}\n\nOCR from screen:\n{ocr}\n\nCaption:"

    # Use LLM; site_id set to video id string if available
    try:
        caption = generate_answer(transcript_snippet, "Provide a 1-2 line caption.", site_id=video_id or "video", mode="general")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Caption generation failed: {e}")

    return {"caption": caption}


@router.post("/snapshots/export_pdf")
def export_pdf(req: ExportRequest):
    """Accepts snapshots array and returns application/pdf bytes.
    Each snapshot should include imageDataUrl, caption, timestamp, title metadata.
    """
    snapshots = req.snapshots
    if not snapshots:
        raise HTTPException(status_code=400, detail="No snapshots provided")

    # Lazy-import heavy libraries
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
        from PIL import Image
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF export dependencies missing: {e}")

    # Create PDF in memory
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    width, height = letter

    for snap in snapshots:
        # Draw title and metadata
        caption = snap.get('caption', '')
        timestamp = snap.get('timestamp', '')
        title = snap.get('title', '') or snap.get('videoUrl', '')

        c.setFont('Helvetica-Bold', 12)
        c.drawString(40, height - 40, title[:80])
        c.setFont('Helvetica', 10)
        c.drawString(40, height - 58, f"Timestamp: {timestamp}")
        # Insert image if present
        imgdata = snap.get('imageDataUrl') or snap.get('image_data_url')
        if imgdata and imgdata.startswith('data:'):
            header, b64 = imgdata.split(',', 1)
            imgbytes = base64.b64decode(b64)
            try:
                # Use PIL to open and ensure RGB mode, then use ReportLab ImageReader
                img = Image.open(io.BytesIO(imgbytes)).convert('RGB')
                iw, ih = img.size
                max_w = width - 80
                max_h = height - 160
                scale = min(max_w / iw, max_h / ih, 1)
                draw_w = iw * scale
                draw_h = ih * scale

                from reportlab.lib.utils import ImageReader
                reader = ImageReader(io.BytesIO(imgbytes))
                c.drawImage(reader, 40, height - 60 - draw_h, width=draw_w, height=draw_h)
            except Exception as e:
                # If image fails, skip but log for debugging
                print(f"[snapshots.export_pdf] image render failed: {e}")
                pass

        # Draw caption below image
        c.setFont('Helvetica-Oblique', 10)
        c.drawString(40, 60, (caption or '')[:800])
        c.showPage()

    c.save()
    buf.seek(0)
    return StreamingResponse(buf, media_type='application/pdf')
