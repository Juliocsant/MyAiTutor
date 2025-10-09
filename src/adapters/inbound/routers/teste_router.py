from fastapi import APIRouter

router = APIRouter(prefix="/api/notes", tags=["notes"])


@router.get("/")
def listar_notas():
    return {"message":"Listando as notas"}


@router.get("/{id}")
def teste(id:float):
    return {"message": f"Hello  :{id} "}    