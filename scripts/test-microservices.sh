
#!/bin/bash
NODE_IP=$(kubectl get nodes -o wide | awk 'NR==2{print $6}')
echo "Test des microservices..."

# Vérifier API Gateway
curl http://$NODE_IP:30080/health

# Lister les livres
curl http://$NODE_IP:30080/api/books

# Créer une commande
curl -X POST http://$NODE_IP:30080/api/orders \
-H "Content-Type: application/json" \
-d '{"customer_name":"John Doe","customer_email":"john@example.com","book_id":1,"quantity":2}'
