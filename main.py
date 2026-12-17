from notion_client import Client
from datetime import datetime
import os

# 노션 연결
notion = Client(auth=os.environ["NOTION_TOKEN"])

# 데이터베이스 ID
DATABASE_ID = "439abac8193a806d8474000cab81eb77"

# 테스트 데이터 입력
notion.pages.create(
    parent={
        "database_id": DATABASE_ID
    },
    properties={
        "종목명": {
            "title": [
                {
                    "text": {
                        "content": "삼성전자"
                    }
                }
            ]
        },
        "티커": {
            "rich_text": [
                {
                    "text": {
                        "content": "005930"
                    }
                }
            ]
        },
        "현재가": {
            "number": 80000
        },
        "등락률": {
            "number": 1.5
        },
        "업데이트": {
            "date": {
                "start": datetime.now().isoformat()
            }
        }
    }
)

print("노션 업데이트 성공!")
