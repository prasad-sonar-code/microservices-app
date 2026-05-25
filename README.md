# 🏗️ Microservices Application

A production-grade microservices architecture with 3 independent services communicating via an API Gateway.

## 🏛️ Architecture

Client → API Gateway (5000) → User Service (5001)
                            → Product Service (5002)

## 🚀 Services

| Service | Port | Description |
|---|---|---|
| API Gateway | 5000 | Single entry point, routes requests |
| User Service | 5001 | Manages user data |
| Product Service | 5002 | Manages product catalog |

## 📡 Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Gateway info |
| GET | /health | Gateway health |
| GET | /services/health | All services health |
| GET | /users | List all users |
| GET | /users/{id} | Get user by ID |
| GET | /products | List all products |
| GET | /products/{id} | Get product by ID |
| GET | /products/category/{cat} | Filter by category |

## 🛠️ Tech Stack
- Python Flask (all services)
- Docker + Docker Compose
- Microservices architecture
- REST APIs

## ⚙️ Run
```bash
sudo docker compose up -d --build
curl http://localhost:5000/services/health
```

## 👤 Author
Prasad Sonar — [GitHub](https://github.com/prasad-sonar-code) | [LinkedIn](https://www.linkedin.com/in/prasad-sonar-ps454)
