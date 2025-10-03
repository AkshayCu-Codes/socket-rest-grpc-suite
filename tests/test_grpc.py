import grpc
import pytest
import grpc_lab.generated.user_service_pb2 as pb2
import grpc_lab.generated.user_service_pb2_grpc as pb2_grpc

GRPC_HOST = "grpc-service"
GRPC_PORT = 5003

@pytest.fixture(scope="module")
def stub():
    channel = grpc.insecure_channel(f"{GRPC_HOST}:{GRPC_PORT}")
    return pb2_grpc.UserServiceStub(channel)

def test_create_user(stub):
    user = stub.CreateUser(pb2.CreateUserRequest(name="Alice", email="alice@mail.com"))
    assert user.name == "Alice"

def test_get_user(stub):
    user = stub.CreateUser(pb2.CreateUserRequest(name="Bob", email="bob@mail.com"))
    fetched = stub.GetUser(pb2.UserRequest(id=user.id))
    assert fetched.id == user.id

def test_get_user_not_found(stub):
    with pytest.raises(grpc.RpcError) as excinfo:
        stub.GetUser(pb2.UserRequest(id="9999"))
    assert excinfo.value.code() == grpc.StatusCode.NOT_FOUND
