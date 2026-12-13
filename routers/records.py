from fastapi import APIRouter, Depends, HTTPException

import database
from auth import check_token
from schemas import RecordCreate, RecordResponse

# token butun endpointlerde yoxlanilir
router = APIRouter(prefix="/records", dependencies=[Depends(check_token)])


@router.post("", response_model=RecordResponse, status_code=201)
async def add_record(record: RecordCreate) -> dict:
    new_id = await database.insert_record(record)
    return {"id": new_id, **record.model_dump()}


@router.get("", response_model=list[RecordResponse])
async def list_records() -> list[dict]:
    return await database.get_all_records()


@router.get("/{record_id}", response_model=RecordResponse)
async def get_record(record_id: int) -> dict:
    record = await database.get_record_by_id(record_id)
    if record is None:
        raise HTTPException(status_code=404, detail=f"Record with id {record_id} not found")
    return record


@router.delete("/{record_id}")
async def delete_record(record_id: int) -> dict:
    deleted = await database.delete_record_by_id(record_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Record with id {record_id} not found")
    return {"message": f"Record {record_id} deleted"}
