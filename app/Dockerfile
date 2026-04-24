FROM public.ecr.aws/nginx/nginx:alpine

# Remove default nginx page
RUN rm -rf /usr/share/nginx/html/*

# Copy application files
COPY index1.html  /usr/share/nginx/html/index.html
COPY logo_bsp_sm.png /usr/share/nginx/html/logo_bsp_sm.png

# Nginx listens on port 80 by default
EXPOSE 80

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD wget -qO- http://localhost/ || exit 1