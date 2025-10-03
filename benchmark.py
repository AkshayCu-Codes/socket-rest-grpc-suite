import time
import requests
import grpc
import socket
import logging
import statistics
import grpc_lab.generated.user_service_pb2 as pb2
import grpc_lab.generated.user_service_pb2_grpc as pb2_grpc


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


REST_URL = "http://localhost:5002/api/users" 
GRPC_URL = "localhost:5003" 
SOCKET_HOST = "localhost"
SOCKET_PORT = 5001
NUM_REQUESTS = 50

def benchmark_rest(num_requests=NUM_REQUESTS):
    """Benchmark REST API performance"""
    logger.info(f"Starting REST benchmark with {num_requests} requests")
    
    times = []
    successful_requests = 0
    
    for i in range(num_requests):
        start = time.time()
        try:
            response = requests.post(
                REST_URL, 
                json={"name": f"user{i}", "email": f"user{i}@benchmark.com"},
                timeout=10
            )
            if response.status_code in [200, 201]:
                successful_requests += 1
        except Exception as e:
            logger.error(f"REST request {i} failed: {e}")
        
        end = time.time()
        times.append(end - start)
    
    total_time = sum(times)
    avg_time = statistics.mean(times) if times else 0
    
    logger.info(f"REST benchmark completed: {successful_requests}/{num_requests} successful")
    return {
        'total_time': total_time,
        'avg_time': avg_time,
        'successful_requests': successful_requests,
        'times': times
    }

def benchmark_grpc(num_requests=NUM_REQUESTS):
    """Benchmark gRPC performance"""
    logger.info(f"Starting gRPC benchmark with {num_requests} requests")
    
    times = []
    successful_requests = 0
    
    try:
        channel = grpc.insecure_channel(GRPC_URL)
        stub = pb2_grpc.UserServiceStub(channel)
        
        for i in range(num_requests):
            start = time.time()
            try:
                user = stub.CreateUser(
                    pb2.CreateUserRequest(
                        name=f"user{i}", 
                        email=f"user{i}@benchmark.com"
                    )
                )
                successful_requests += 1
            except Exception as e:
                logger.error(f"gRPC request {i} failed: {e}")
            
            end = time.time()
            times.append(end - start)
    
    except Exception as e:
        logger.error(f"Failed to connect to gRPC service: {e}")
        return {
            'total_time': 0,
            'avg_time': 0,
            'successful_requests': 0,
            'times': []
        }
    
    total_time = sum(times)
    avg_time = statistics.mean(times) if times else 0
    
    logger.info(f"gRPC benchmark completed: {successful_requests}/{num_requests} successful")
    return {
        'total_time': total_time,
        'avg_time': avg_time,
        'successful_requests': successful_requests,
        'times': times
    }

def benchmark_socket(num_requests=NUM_REQUESTS):
    """Benchmark socket communication performance"""
    logger.info(f"Starting Socket benchmark with {num_requests} requests")
    
    times = []
    successful_requests = 0
    
    for i in range(num_requests):
        start = time.time()
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(10)
                s.connect((SOCKET_HOST, SOCKET_PORT))
                message = f"benchmark message {i}"
                s.sendall(message.encode('utf-8'))
                response = s.recv(1024)
                if response:
                    successful_requests += 1
        except Exception as e:
            logger.error(f"Socket request {i} failed: {e}")
        
        end = time.time()
        times.append(end - start)
    
    total_time = sum(times)
    avg_time = statistics.mean(times) if times else 0
    
    logger.info(f"Socket benchmark completed: {successful_requests}/{num_requests} successful")
    return {
        'total_time': total_time,
        'avg_time': avg_time,
        'successful_requests': successful_requests,
        'times': times
    }

def print_benchmark_results(name, results):
    """Print formatted benchmark results"""
    print(f"\n{name} Benchmark Results:")
    print(f"  Total time: {results['total_time']:.3f} seconds")
    print(f"  Average time per request: {results['avg_time']*1000:.2f} ms")
    print(f"  Successful requests: {results['successful_requests']}/{NUM_REQUESTS}")
    print(f"  Requests per second: {results['successful_requests']/results['total_time']:.2f}" if results['total_time'] > 0 else "  Requests per second: 0")
    
    if results['times']:
        print(f"  Min time: {min(results['times'])*1000:.2f} ms")
        print(f"  Max time: {max(results['times'])*1000:.2f} ms")
        print(f"  Median time: {statistics.median(results['times'])*1000:.2f} ms")

if __name__ == "__main__":
    print("Distributed Systems Communication Benchmark")
    print("=" * 50)
    
    # Run benchmarks
    socket_results = benchmark_socket()
    rest_results = benchmark_rest()
    grpc_results = benchmark_grpc()
    print_benchmark_results("Socket", socket_results)
    print_benchmark_results("REST", rest_results)
    print_benchmark_results("gRPC", grpc_results)
    print("\n" + "=" * 50)
    print("PERFORMANCE COMPARISON SUMMARY")
    print("=" * 50)
    
    results = [
        ("Socket", socket_results),
        ("REST", rest_results),
        ("gRPC", grpc_results)
    ]
    
    # Sort by average time (fastest first)
    results.sort(key=lambda x: x[1]['avg_time'] if x[1]['avg_time'] > 0 else float('inf'))
    
    for i, (name, result) in enumerate(results, 1):
        if result['avg_time'] > 0:
            print(f"{i}. {name}: {result['avg_time']*1000:.2f} ms avg, {result['successful_requests']/result['total_time']:.2f} req/sec")
        else:
            print(f"{i}. {name}: Failed to complete benchmark")
    
    print("\nNote: Ensure all services are running before benchmarking!")
    print("Use 'docker-compose up' to start all services.")
