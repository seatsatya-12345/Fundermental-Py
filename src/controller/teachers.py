from fastapi import APIRouter, Body, HTTPException, Path, File, Query, UploadFile, Response
from bson import ObjectId
from src.model.teachers import TeacherRequest, TeacherResponse, teacher_res
from src.service.teachers import (
    insert_teacher, find_teacher, find_teachers, paginate,
    delete_teacher, update_teacher, update_teacher_photo
)
from src.config.cloudinary import to_cloudinary

teacher_router = APIRouter()

def validate_object_id(id: str) -> ObjectId:
    if not ObjectId.is_valid(id):
        raise HTTPException(422,"Invalid teacher id")
    return ObjectId(id)

@teacher_router.post("/api/teachers", tags=["teachers"], response_model=TeacherResponse)
async def store(body: TeacherRequest = Body(...)) -> TeacherResponse:
    oid = insert_teacher(body.first_name, body.last_name, body.email)
    teacher = find_teacher(oid)
    return teacher_res(teacher)

@teacher_router.get("/api/teachers", summary="Get all teachers", tags=["teachers"])
async def index(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = Query(None, max_length=100, description="Search by email"),
):
    teachers = find_teachers(page, size, search)
    items = [teacher_res(t) for t in teachers]

    total, pages = paginate(size, search)
    return {"rows": items, "total": total, "pages": pages, "current": page, "size": size}

@teacher_router.get("/api/teachers/{id}", summary="get teacher by id", tags=["teachers"], response_model=TeacherResponse)
async def find(id: str = Path(..., min_length=24, max_length=24)) -> TeacherResponse:
    oid = validate_object_id(id)
    teacher = find_teacher(oid)
    if teacher is None:
        raise HTTPException(422,"Teacher cannot found")
    return teacher_res(teacher)

@teacher_router.put("/api/teachers/{id}", summary="update by id", tags=["teachers"], response_model=TeacherResponse)
async def update(
    id: str = Path(..., max_length=40),
    body: TeacherRequest = Body(...),
) -> TeacherResponse:
    oid = validate_object_id(id)
    teacher = find_teacher(oid)
    if teacher is None:
        raise HTTPException(422,"Teacher cannot found")

    update_teacher(oid, body.first_name, body.last_name, body.email)
    teacher = find_teacher(oid)
    return teacher_res(teacher)

@teacher_router.delete("/api/teachers/{id}", summary="delete by id", tags=["teachers"])
async def destroy(id: str = Path(...,  max_length=40)):
    oid = validate_object_id(id)
    teacher = find_teacher(oid)
    if teacher is None:
        raise HTTPException(422,"Teacher cannot found")

    delete_teacher(oid)
    return Response(status_code=204)

@teacher_router.post("/api/teachers-photo/{id}", summary="upload photo", tags=["teachers"])
async def update_photo(
    id: str = Path(...,  max_length=40),
    photo: UploadFile = File(...),
):
    oid = validate_object_id(id)
    teacher = find_teacher(oid)
    if teacher is None:
        raise HTTPException(422,"Teacher cannot found")

    if photo.content_type not in ["image/png", "image/jpeg"]:
        raise HTTPException(422,"Only PNG/JPG allowed")

    
    content = await photo.read()
    if len(content) > 1_048_576:
        raise HTTPException(422,"File too large")
    photo.file.seek(0)

    url = to_cloudinary(photo)
    update_teacher_photo(oid, url)
    return {"photo": url}
