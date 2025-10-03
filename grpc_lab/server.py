import grpc
from concurrent import futures
import generated.user_service_pb2 as pb2
import generated.user_service_pb2_grpc as pb2_grpc

users = {}

class UserService(pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        user = users.get(request.id)
        if not user:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("User not found")
            return pb2.User()
        return user

    def CreateUser(self, request, context):
        user_id = str(len(users) + 1)
        user = pb2.User(id=user_id, name=request.name, email=request.email)
        users[user_id] = user
        return user

    def UpdateUser(self, request, context):
        if request.id not in users:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("User not found")
            return pb2.User()
        user = pb2.User(id=request.id, name=request.name, email=request.email)
        users[request.id] = user
        return user

    def DeleteUser(self, request, context):
        if request.id in users:
            del users[request.id]
        return pb2.Empty()

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port("[::]:5003")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
