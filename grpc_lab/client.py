import grpc
import generated.user_service_pb2 as pb2
import generated.user_service_pb2_grpc as pb2_grpc

def run():
    channel = grpc.insecure_channel("localhost:5003")
    stub = pb2_grpc.UserServiceStub(channel)

    user = stub.CreateUser(pb2.CreateUserRequest(name="Alice", email="alice@mail.com"))
    print("Created:", user)
    fetched = stub.GetUser(pb2.UserRequest(id=user.id))
    print("Fetched:", fetched)

if __name__ == "__main__":
    run()
