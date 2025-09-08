from typing import List, Tuple

def chunk_pages(pages: List[str], chunk_size: int = 900, chunk_overlap: int = 150) -> List[str]:
    """Takes pages from read_pdf and retuns (chunks, page_map)."""
    chunks: List[str] = []

    full_text = " ".join(pages)
    text_length = len(full_text)

    if text_length == 0:
        return chunks
    
    start = 0

    while start < text_length:
        # calculate end index ensuring it doesn't exceed text length
        end = min(start + chunk_size, text_length)
        # Extract chunk and strip leading/trailing whitespace
        chunk = full_text[start:end].strip()
        if chunk:  # Only add non-empty chunks
            chunks.append(chunk)
        
        # If this was the last chunk, break
        if end == text_length:
            break

        start = end - chunk_overlap  # Move start back by overlap for next chunk
    return chunks