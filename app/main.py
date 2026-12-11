from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from fastapi import FastAPI, HTTPException
from .memo_model import MemoCreateModel

app = FastAPI(title="Memo API Server", description="Memo API Server")

record = dict()  # {}

@app.get("/health")
def health():
    """ Health Check """
    print("health 가 실행 합니다......")
    return {"status": "OK"}

@app.get("/memo/getall")
def getall():
    """ Memo 데이터 전체 조회 """
    print("Memo 데이터를 가지고 오고 있습니다.......")
    return record

@app.get("/memo/get/{id}", description="ID로 MEMO 조회")
def get(id:str):
    """ Memo 데이터 전체 조회 """
    if id not in record:
        raise HTTPException(status_code=422, detail="ID정보가 없습니다.")
    memo = record[id]
    return memo

@app.delete("/memo/delete/{id}")
def delete(id:str):
    """ Memo 데이터 삭제 특정 ID """
    if id not in record:
        raise HTTPException(status_code=422, detail="ID정보가 없습니다.")   
    return record.pop(id)

@app.post("/memo/create")
def create(memo: MemoCreateModel):
    """ MEMO 입력 """
    print(memo)
    dict_memo = memo.model_dump()

    now = datetime.now(timezone(timedelta(hours=9)))
    now_str = now.strftime("%Y년%m월%d일 시간:%H:%M:%S")
    key = now.strftime("%Y%m%d%H%M%S%f")

    dict_memo["key"] = key
    dict_memo["date"] = now_str

    print(dict_memo) # {}
    # {} 
    record[dict_memo["key"]] = dict_memo

    return dict_memo


@app.put("/memo/update/{id}")
def update(id:str, memo_model:MemoCreateModel):
    """ MEMO 수정 """
    if id not in record:
        raise HTTPException(status_code=422, detail="ID정보가 없습니다.")    

    now = datetime.now(timezone(timedelta(hours=9)))
    now_str = now.strftime("%Y년%m월%d일 시간:%H:%M:%S")

    memo = record[id]
    memo["title"] = memo_model.title
    memo["content"] = memo_model.content
    memo["date"] = now_str

    return memo
