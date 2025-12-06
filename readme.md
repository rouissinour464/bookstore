structure de projet :
microservices-bookstore/
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── html/index.html
├── services/
│   ├── api-gateway/
│   │   ├── Dockerfile
│   │   ├── gateway.py
│   │   └── requirements.txt
│   ├── book-service/
│   │   ├── Dockerfile
│   │   ├── book_service.py
│   │   └── requirements.txt
│   └── order-service/
│       ├── Dockerfile
│       ├── order_service.py
│       └── requirements.txt
├── k8s/
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── database.yaml
│   ├── api-gateway.yaml
│   ├── book-service.yaml
│   └── order-service.yaml
├── scripts/
│   ├── deploy.sh
│   ├── test-microservices.sh
│   └── seed-data.sh
└── README.md




Principe général
L’application suit une architecture microservices orchestrée par Kubernetes (K3s). Elle est composée de plusieurs couches qui interagissent :


Frontend (Nginx)

Sert l’interface utilisateur (HTML/CSS/JS).
Exposé via un NodePort pour être accessible depuis l’extérieur.
Toutes les requêtes API passent par l’API Gateway.



API Gateway (Flask)

Point d’entrée unique pour le backend.
Fait le routage des requêtes vers les microservices appropriés :

/api/books/* → Book Service
/api/orders/* → Order Service


Implémente :

Agrégation des statuts (endpoint /health).
Gestion des erreurs (si un service est indisponible).
Load balancing (via Kubernetes).





Microservices Backend (Flask)

Book Service : CRUD des livres, gestion du stock.
Order Service : Création des commandes, communication avec Book Service pour vérifier et réserver le stock.
Chaque service est indépendant, déployé dans un pod Kubernetes avec un ClusterIP (accessible uniquement dans le cluster).



Base de données PostgreSQL

Partagée entre les deux services (tables books et orders).
Connexion via ConfigMap et Secrets pour les credentials.




Méthode de communication

Frontend → API Gateway : HTTP (via NodePort).
API Gateway → Microservices : HTTP interne (via DNS Kubernetes, ex. http://book-service:5001).
Microservices → Base de données : Connexion TCP PostgreSQL.
Service Discovery : Kubernetes DNS (book-service.default.svc.cluster.local).


Pourquoi cette méthode ?

API Gateway Pattern :

Centralise la sécurité, le routage, la journalisation.
Simplifie le frontend (un seul point d’accès).


Microservices :

Chaque service a une responsabilité unique.
Permet scalabilité indépendante (ex. Book Service peut avoir plus de réplicas si beaucoup de lectures).


Kubernetes (K3s) :

Gère le déploiement, la mise à l’échelle, la tolérance aux pannes.
DNS interne pour la communication.




 Lien Frontend ↔ Backend

Le Frontend ne connaît que l’API Gateway (ex. http://<node-ip>:30080/api/books).
L’API Gateway traduit et redirige vers les microservices.
Les microservices ne sont jamais exposés directement à l’extérieur (sécurité + isolation).





Flux technique résumé :
Client → Frontend → API Gateway → Order Service → Book Service → PostgreSQL