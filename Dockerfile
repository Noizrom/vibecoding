FROM nginx:alpine

# Remove default nginx static assets and copy the presentation deck
RUN rm -rf /usr/share/nginx/html/*
COPY deck/ /usr/share/nginx/html/

EXPOSE 80
