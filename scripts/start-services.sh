echo "Starting port-forward for all services..."
echo "Press Ctrl+C to stop all services"

kubectl port-forward service/empl-cre 8001:80 &
kubectl port-forward service/empl-get 8002:80 &
kubectl port-forward service/empl-upd 8003:80 &
kubectl port-forward service/empl-del 8004:80 &

echo "Services started:"
echo "  empl-cre: http://localhost:8001"
echo "  empl-get: http://localhost:8002"
echo "  empl-upd: http://localhost:8003"
echo "  empl-del: http://localhost:8004"
echo ""
echo "Open frontend/index.html in the browser"
echo ""
echo "Press Ctrl+C to stop..."

wait

