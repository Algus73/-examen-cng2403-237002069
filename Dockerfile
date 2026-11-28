# Imagen oficial ligera de Nginx basada en Alpine Linux
FROM nginx:alpine

# Reemplazar el archivo HTML de bienvenida por nuestro portal de analisis comercial
COPY index.html /usr/share/nginx/html/index.html

# Exponer el puerto estándar HTTP
EXPOSE 80

# Iniciar servidor Nginx
CMD ["nginx", "-g", "daemon off;"]
