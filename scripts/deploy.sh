
#!/bin/bash
echo "Déploiement des microservices sur K3s..."
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/database.yaml
kubectl apply -f k8s/api-gateway.yaml
kubectl apply -f k8s/book-service.yaml
kubectl apply -f k8s/order-service.yaml
kubectl apply -f k8s/databasesvc.yaml
kubectl apply -f k8s/api-gatewaysvc.yaml
kubectl apply -f k8s/book-servicesvc.yaml
kubectl apply -f k8s/order-servicesvc.yaml
echo "Déploiement terminé !"
