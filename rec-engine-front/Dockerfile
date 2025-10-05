# recai-front/Dockerfile
FROM node:20-alpine

WORKDIR /app

# Copier et installer les dépendances
COPY package*.json ./
RUN npm install

# Copier le reste de l’application
COPY . .

EXPOSE 3000
CMD ["npm", "run", "dev"]
