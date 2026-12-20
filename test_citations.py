from rag.chunking import Chunk
from rag.answer import Answer, Citation, verify_citations

chunks = [
    Chunk(
        id="test#0",
        doc_id="test",
        text="צריכת דלק\nמשולבת: 18.5 ק״מ לליטר",
        meta={}
    )
]

answer = Answer(
    answer="תשובה לבדיקה",
    insufficient_context=False,
    citations=[
        Citation(chunk_id="test#0", quote="18.5 ק״מ לליטר"),
        Citation(chunk_id="test#0", quote="25 ק״מ לליטר"),
        Citation(chunk_id="test#99", quote="18.5 ק״מ לליטר"),
        Citation(chunk_id="test#0", quote="צריכת דלק משולבת"),
        Citation(chunk_id="test#0", quote="")
    ]
)

bad = verify_citations(answer, chunks)

assert bad == [
    answer.citations[1],
    answer.citations[2],
    answer.citations[4]
]

print("All citation tests passed!")