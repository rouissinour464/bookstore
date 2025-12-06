
#!/bin/bash
NODE_IP=$(kubectl get nodes -o wide | awk 'NR==2{print $6}')
echo "Ajout de livres via API Gateway..."
curl -X POST http://$NODE_IP:30080/api/books \
-H "Content-Type: application/json" \
-d '{"title":"Clean Code","author":"Robert Martin","price":29.99,"stock":10,"isbn":"978-0132350884"}'

curl -X POST http://$NODE_IP:30080/api/books \
-H "Content-Type: application/json" \
