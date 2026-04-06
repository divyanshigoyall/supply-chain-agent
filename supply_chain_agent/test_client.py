import os
import traceback
from typing import Any
from uuid import uuid4

from a2a.client import A2ACardResolver, A2AClient
from a2a.types import (
    SendMessageResponse,
    GetTaskResponse,
    SendMessageSuccessResponse,
    Task,
    TaskState,
    SendMessageRequest,
    MessageSendParams,
    GetTaskRequest,
    TaskQueryParams,
)
import httpx

AGENT_URL = os.getenv("AGENT_URL", "http://localhost:10000")


def create_send_message_payload(
    text: str, task_id: str | None = None, context_id: str | None = None
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "message": {
            "role": "user",
            "parts": [{"kind": "text", "text": text}],
            "messageId": uuid4().hex,
        },
    }

    if task_id:
        payload["message"]["taskId"] = task_id

    if context_id:
        payload["message"]["contextId"] = context_id

    return payload


def print_json_response(response: Any, description: str) -> None:
    print(f"--- {description} ---")
    if hasattr(response, "root"):
        print(f"{response.root.model_dump_json(exclude_none=True)}\n")
    else:
        print(f"{response.model_dump(mode='json', exclude_none=True)}\n")


# ---------------------------------------------------
# 🚀 SINGLE TURN TEST
# ---------------------------------------------------
async def run_single_turn_test(client: A2AClient) -> None:
    send_message_payload = create_send_message_payload(
        text="Check for supply chain disruptions in Mumbai"
    )

    request = SendMessageRequest(
        id=str(uuid4()), params=MessageSendParams(**send_message_payload)
    )

    print("--- ✉️ Single Turn Request ---")

    response: SendMessageResponse = await client.send_message(request)
    print_json_response(response, "📥 Single Turn Response")

    if not isinstance(response.root, SendMessageSuccessResponse):
        print("❌ Non-success response")
        return

    if not isinstance(response.root.result, Task):
        print("❌ Not a task response")
        return

    task_id: str = response.root.result.id

    print("--- ❔ Query Task ---")

    get_request = GetTaskRequest(
        id=str(uuid4()), params=TaskQueryParams(id=task_id)
    )
    get_response: GetTaskResponse = await client.get_task(get_request)

    print_json_response(get_response, "📥 Query Task Response")


# ---------------------------------------------------
# 🔁 MULTI TURN TEST
# ---------------------------------------------------
async def run_multi_turn_test(client: A2AClient) -> None:
    print("--- 📝 Multi-Turn Request ---")

    # 🔹 First Turn
    first_turn_payload = create_send_message_payload(
        text="Predict demand for rice"
    )

    request1 = SendMessageRequest(
        id=str(uuid4()), params=MessageSendParams(**first_turn_payload)
    )

    first_turn_response: SendMessageResponse = await client.send_message(request1)
    print_json_response(first_turn_response, "📥 First Turn Response")

    context_id: str | None = None

    if isinstance(first_turn_response.root, SendMessageSuccessResponse) and isinstance(
        first_turn_response.root.result, Task
    ):
        task: Task = first_turn_response.root.result
        context_id = task.context_id

        # 🔹 Second Turn (if needed)
        if task.status.state == TaskState.input_required and context_id:
            print("--- 📝 Second Turn ---")

            second_turn_payload = create_send_message_payload(
                "for Delhi region", task.id, context_id
            )

            request2 = SendMessageRequest(
                id=str(uuid4()), params=MessageSendParams(**second_turn_payload)
            )

            second_turn_response = await client.send_message(request2)

            print_json_response(
                second_turn_response, "📥 Second Turn Response"
            )
        else:
            print("--- ✅ No further input required ---")


# ---------------------------------------------------
# 🧠 MAIN
# ---------------------------------------------------
async def main() -> None:
    print(f"--- 🔄 Connecting to agent at {AGENT_URL} ---")

    try:
        async with httpx.AsyncClient() as httpx_client:

            resolver = A2ACardResolver(
                httpx_client=httpx_client,
                base_url=AGENT_URL,
            )

            agent_card = await resolver.get_agent_card()

            client = A2AClient(
                httpx_client=httpx_client,
                agent_card=agent_card,
            )

            print("--- ✅ Connected successfully ---")

            await run_single_turn_test(client)
            await run_multi_turn_test(client)

    except Exception as e:
        traceback.print_exc()
        print(f"❌ Error: {e}")
        print("Make sure agent server is running.")


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())