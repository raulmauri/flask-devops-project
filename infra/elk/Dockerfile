FROM docker.elastic.co/beats/filebeat:8.11.1

USER root

# Copiar archivo de configuración
COPY filebeat.yml /usr/share/filebeat/filebeat.yml

# Ajustar permisos
RUN chown root:root /usr/share/filebeat/filebeat.yml \
    && chmod 644 /usr/share/filebeat/filebeat.yml

# Crear directorio de logs dentro del contenedor
#RUN mkdir -p /usr/share/filebeat/logs
#RUN chown root:root /usr/share/filebeat/logs

USER root