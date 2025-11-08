echo "=== Step 1: Build Docker images ==="
./build-images.sh

echo ""
echo "=== Step 2: Load images into minikube ==="
docker save empl-cre:latest empl-del:latest empl-upd:latest empl-get:latest | minikube image load -

echo ""
echo "=== Step 3: Apply Kubernetes manifests ==="
kubectl apply -f storage.yaml
kubectl apply -f empl_cre/deployment.yaml -f empl_cre/service.yaml
kubectl apply -f empl_del/deployment.yaml -f empl_del/service.yaml
kubectl apply -f empl_upd/deployment.yaml -f empl_upd/service.yaml
kubectl apply -f empl_get/deployment.yaml -f empl_get/service.yaml

echo ""
echo "=== Step 4: Wait for pods to be ready ==="
kubectl wait --for=condition=ready pod -l app=empl-cre --timeout=60s
kubectl wait --for=condition=ready pod -l app=empl-del --timeout=60s
kubectl wait --for=condition=ready pod -l app=empl-upd --timeout=60s
kubectl wait --for=condition=ready pod -l app=empl-get --timeout=60s

echo ""
echo "=== Step 5: Check status ==="
kubectl get pods
kubectl get services

echo ""
echo "=== Done! ==="
echo "To start port-forward use:"
echo " cd frontend && ./start-services.sh"
