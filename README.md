# Assignment - 1 Akshay Channapla Udaya Kumar - 25211966
# Distributed Systems Lab - Synchronous Communication

This comprehensive lab demonstrates synchronous communication patterns in distributed systems using three different approaches:
1. **Socket-based Communication** - Low-level TCP socket programming
2. **REST API** - HTTP-based RESTful web services
3. **gRPC** - High-performance RPC framework with Protocol Buffers


## 📁 Project Structure

```
LAB-1/
├── socket-lab/                
│   ├── server.py              
│   ├── client.py              
│   ├── Dockerfile             
│   └── requirements.txt       
├── rest-lab/                  
│   ├── app.py             
│   ├── models.py          
│   ├── Dockerfile            
│   └── requirements.txt    
├── grpc_lab/                
│   ├── proto/                
│   │   └── user_service.proto
│   ├── generated/            
│   ├── server.py             
│   ├── client.py         
│   ├── Dockerfile           
│   └── requirements.txt       
├── tests/                     
│   ├── test_socket.py         
│   ├── test_rest.py           
│   └── test_grpc.py           
├── benchmark.py               
├── docker-compose.yml         
└── wait_for_services.py       
```

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.9+ (for local development)
- Git

### Running the Complete System

1. **Clone and navigate to the project:**
   ```bash
   git clone <repository-url>
   cd LAB-1
   ```

2. **Start all services using Docker Compose:**
   ```bash
   docker-compose up --build
   ```

3. **Verify services are running:**
   - Socket Server: `localhost:5001`
   - REST API: `localhost:5002`
   - gRPC Service: `localhost:5003`
   - REST Dashboard: `http://localhost:5002`

4. **Run tests:**
   ```bash
   docker-compose run test-runner
   ```

##  Individual Service Usage

### Socket-based Communication

The socket server provides a multi-threaded TCP server that:
- Accepts multiple concurrent connections
- Converts received messages to uppercase
- Forwards messages to the REST dashboard
- Provides comprehensive logging

**Starting the socket server locally:**
```bash
cd socket-lab
pip install -r requirements.txt
python server.py
```

**Using the socket client:**
```bash
cd socket-lab
# Send a single message
python client.py "hello world"

# Interactive mode
python client.py --interactive

# Run test suite
python client.py --test
```

### REST API

The REST API provides full CRUD operations for user management with:
- Input validation and error handling
- Email uniqueness constraints
- Comprehensive logging
- Dashboard interface

**API Endpoints:**
- `GET /api/users` - List all users
- `GET /api/users/<id>` - Get specific user
- `POST /api/users` - Create new user
- `PUT /api/users/<id>` - Update user
- `DELETE /api/users/<id>` - Delete user
- `GET /` - Dashboard interface

**Example API Usage:**
```bash
# 1. Create a new user
$body = @{ name = "Alice"; email = "alice@example.com" } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:5002/api/users -Method Post -Body $body -ContentType "application/json"

# 2. List all users
Invoke-RestMethod -Uri http://localhost:5002/api/users -Method Get

# 3. Get a specific user (ID=1)
Invoke-RestMethod -Uri http://localhost:5002/api/users/1 -Method Get

# 4. Update a user (ID=1)
$body = @{ name = "Alice Smith"; email = "alice.smith@example.com" } | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:5002/api/users/1 -Method Put -Body $body -ContentType "application/json"

# 5. Delete a user (ID=1)
Invoke-RestMethod -Uri http://localhost:5002/api/users/1 -Method Delete

```

### gRPC Service

The gRPC service implements the UserService with:
- Protocol Buffer message definitions
- Efficient binary serialization
- Type-safe service contracts
- Error handling with gRPC status codes

**Service Methods:**
- `GetUser(UserRequest)` - Retrieve user by ID
- `CreateUser(CreateUserRequest)` - Create new user
- `UpdateUser(UpdateUserRequest)` - Update existing user
- `DeleteUser(UserRequest)` - Delete user

**Running gRPC client:**
```bash
cd grpc_lab
python client.py
```

## Performance Benchmarking

Run the comprehensive benchmark to compare all three communication methods:

```bash
# Ensure all services are running first
docker-compose up -d

# Run benchmark
python benchmark.py
```

The benchmark measures:
- Total execution time
- Average request latency
- Requests per second
- Success rate
- Min/Max/Median response times

**Expected Performance Characteristics:**
- **Socket**: Lowest latency, highest throughput for simple operations
- **gRPC**: Efficient binary serialization, good for complex data
- **REST**: Human-readable, widely supported, higher overhead

##  Testing

The project includes comprehensive test suites for all components:

**Run all tests:**
```bash
docker-compose run test-runner
```

**Run specific test suites:**
```bash
# Socket tests
python -m pytest tests/test_socket.py -v

# REST API tests  
python -m pytest tests/test_rest.py -v

# gRPC tests
python -m pytest tests/test_grpc.py -v
```

**Test Coverage:**
- Connection establishment and error handling
- Message round-trip communication
- CRUD operations validation
- HTTP status code verification
- gRPC service method invocation
- Data serialization/deserialization

##  Docker Configuration

Each service is containerized with optimized Dockerfiles:

**Key Features:**
- Multi-stage builds for smaller images
- Proper dependency management
- Health checks and graceful shutdown
- Service discovery via Docker networking
- Volume mounting for development

**Docker Compose Services:**
- `socket-service`: Socket server on port 5001
- `rest-service`: Flask API on port 5002  
- `grpc-service`: gRPC server on port 5003
- `test-runner`: Automated test execution

##  System Design and Architecture
![Lab Architecture Diagram](lab_architecture_diagram.png)

### Communication Patterns

1. **Socket Communication (TCP)**
   - Direct TCP socket connections
   - Custom protocol implementation
   - Manual message framing and parsing
   - Lowest-level network programming

2. **REST API (HTTP)**
   - Standard HTTP methods (GET, POST, PUT, DELETE)
   - JSON message format
   - Stateless request-response model
   - Web-standard error codes and headers

3. **gRPC (HTTP/2)**
   - Protocol Buffer message definitions
   - Strongly-typed service contracts
   - Binary serialization for efficiency
   - Built-in error handling and streaming support

### Synchronous Communication

All implementations demonstrate **synchronous communication** where:
- Client sends request and waits for response
- Server processes request and returns result
- Communication blocks until completion
- Request-response pattern is maintained

### Inter-service Communication

The socket server demonstrates service integration by:
- Receiving messages via TCP sockets
- Processing messages (uppercase conversion)
- Forwarding messages to REST API via HTTP
- Providing unified logging and monitoring

## 🛠️ Development and Customization

### Local Development Setup

```bash
# Set up Python virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Generate gRPC code (if modified)
cd grpc_lab
python -m grpc_tools.protoc --python_out=generated --grpc_python_out=generated --proto_path=proto proto/user_service.proto
```

## 📈 Performance Optimization

### Socket Server Optimizations
- Multi-threading for concurrent connections
- Connection pooling and reuse
- Efficient buffer management
- Graceful error handling and recovery

### REST API Optimizations
- Input validation to prevent processing invalid data
- Database connection pooling (when using persistent storage)
- Response caching for frequently accessed data
- Compression for large responses

### gRPC Optimizations
- Connection multiplexing over HTTP/2
- Binary serialization reduces message size
- Streaming for large data transfers
- Built-in load balancing and retry mechanisms

## 🚨 Troubleshooting

### Common Issues

1. **Port Conflicts:**
   ```bash
   # Check if ports are in use
   netstat -an | grep :5001
   netstat -an | grep :5002
   netstat -an | grep :5003
   ```

2. **Service Not Ready:**
   ```bash
   # Wait for services to start
   python wait_for_services.py
   ```

3. **gRPC Import Errors:**
   ```bash
   # Regenerate gRPC files
   cd grpc_lab
   python -m grpc_tools.protoc --python_out=generated --grpc_python_out=generated --proto_path=proto proto/user_service.proto
   ```

4. **Docker Build Issues:**
   ```bash
   # Clean rebuild
   docker-compose down
   docker-compose build --no-cache
   docker-compose up
   ```

### Debugging

Enable detailed logging by setting environment variables:
```bash
export PYTHONUNBUFFERED=1
export LOG_LEVEL=DEBUG
```

View service logs:
```bash
docker-compose logs socket-service
docker-compose logs rest-service
docker-compose logs grpc-service
```

## 📚 Additional Resources

- [gRPC Official Documentation](https://grpc.io/docs/)
- [Flask REST API Guide](https://flask-restful.readthedocs.io/)
- [Python Socket Programming](https://docs.python.org/3/library/socket.html)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Protocol Buffers Guide](https://developers.google.com/protocol-buffers)

## 🎓 Learning Outcomes

Upon completing this lab, I have:

1. **Technical Skills:**
   - Implemented three different communication patterns
   - Worked with containerization and service orchestration
   - Gained experience with Python networking libraries
   - Understanding of synchronous vs asynchronous communication

2. **System Design Knowledge:**
   - Trade-offs between different communication approaches
   - Performance characteristics of various protocols
   - Error handling and resilience patterns
   - Service integration and inter-process communication

3. **Practical Experience:**
   - Docker containerization and multi-service deployment
   - API design and implementation
   - Testing distributed systems
   - Performance benchmarking and optimization

---
