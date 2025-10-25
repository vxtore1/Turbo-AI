from fastapi import Response

async def export_flashcards_csv(project_id: int):
    # Placeholder: in a real app, fetch cards from DB
    csv = "Q,A\nWhat is AI?,Artificial Intelligence"
    return Response(content=csv, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=flashcards.csv"})

async def export_notes_md(project_id: int):
    md = "# Notes\n\n- Example note"
    return Response(content=md, media_type="text/markdown")

async def export_quiz_json(project_id: int):
    js = '{"quiz":[{"q":"Example?","a":"Yes"}]}'
    return Response(content=js, media_type="application/json")
