import json

from pymilvus import AsyncMilvusClient
from squint_core.config import require_env

# pymilvus fails its connect handshake as soon as the server refuses the connection. Marking the
# handshake waitForReady makes gRPC keep reconnecting with backoff until the connect timeout, so a
# worker that starts before Milvus waits for it instead of exiting.
CONNECT_METHOD = {"service": "milvus.proto.milvus.MilvusService", "method": "Connect"}
WAIT_FOR_CONNECT_SERVICE_CONFIG = json.dumps(
    {"methodConfig": [{"name": [CONNECT_METHOD], "waitForReady": True}]}
)
CONNECT_TIMEOUT_SECONDS = 300


def create_client() -> AsyncMilvusClient:
    return AsyncMilvusClient(
        uri=require_env("MILVUS_URI"),
        ca_pem_path=require_env("MILVUS_CA_PEM_PATH"),
        client_pem_path=require_env("MILVUS_CLIENT_PEM_PATH"),
        client_key_path=require_env("MILVUS_CLIENT_KEY_PATH"),
        timeout=CONNECT_TIMEOUT_SECONDS,
        grpc_options={"grpc.service_config": WAIT_FOR_CONNECT_SERVICE_CONFIG},
    )
