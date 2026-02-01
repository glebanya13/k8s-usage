# 👨‍💻 Employee Management (K8S)
A microservices-based application for managing employee data—create, update, delete, and retrieve records. This repository demonstrates hands-on Kubernetes (k8s) deployment and management of scalable microservices.

## 🚀 Features
- **Create Employee**: The system allows for the creation of new employee records, including attributes such as ID, name, position, and email.
- **Update Employee**: Existing employee records can be updated, with validation to prevent conflicts, such as duplicate email addresses.
- **Delete Employee**: Employee records can be deleted based on their ID, ensuring that the system remains up-to-date and accurate.
- **Get Employee**: The system provides endpoints for retrieving employee records, either all at once or by specific ID, facilitating easy access to employee data.
- **Health Checks**: Basic health check and root endpoints are included for monitoring the services, ensuring they are operational and responsive.

## 🛠️ Tech Stack
- **FastAPI**: Used as the web framework for building the APIs.
- **Starlette**: Utilized for handling CORS requests.
- **Pydantic**: Employed for defining the structure of the employee data models.
- **Logging**: Implemented for logging events and errors.
- **JSON and OS**: Used for interacting with the JSON data file.
- **Kubernetes**: The system is deployed using Kubernetes, with Service objects defined for each service.
- **Docker**: Docker images are used for containerization.
- **Persistent Volume Claim (PVC)**: Used for requesting storage resources for the application.

## 📦 Installation
### Prerequisites
- Kubernetes cluster
- Docker
- FastAPI
- Pydantic
- Starlette

### Installation Steps
1. Clone the repository.
2. Build the Docker images for each service.
3. Apply the Kubernetes configurations (deployments and services).
4. Configure the Persistent Volume Claim for storage.

## 💻 Usage
1. Access the services through their respective endpoints.
2. Use the `create` endpoint to add new employee records.
3. Utilize the `update` endpoint to modify existing records.
4. Employ the `delete` endpoint to remove employee records.
5. Leverage the `get` endpoint to retrieve employee data.

## 📂 Project Structure
```
empl_cre/
|-- main.py
|-- service.yaml
|-- deployment.yaml
empl_upd/
|-- main.py
|-- service.yaml
|-- deployment.yaml
empl_del/
|-- main.py
|-- service.yaml
|-- deployment.yaml
empl_get/
|-- main.py
|-- service.yaml
|-- deployment.yaml
storage.yaml
template/
|-- index.html
README.md
```

## 🤝 Contributing
Contributions are welcome. Please submit a pull request with your changes and a brief description of what you've added or modified.

## 📝 License
This project is licensed under the MIT License.

## 📬 Contact
For questions, suggestions, or issues, please contact us at [glebanya.com@gmail.com](mailto:glebanya.com@gmail.com).
