Estructura de directorios y archivos 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.001.png)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.002.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.003.jpeg)

*git branch -M main* 

*git remote add origin git@github.com:raulmauri/flask-devops-project.git git push -u origin main ![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.004.png)*

**Paso 1: Construir la imagen localmente** 

*cd /mnt/d/DEVOPS/MODULO\ 4/examen/flask-devops-project docker build -t project-flask:latest ./app* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.005.jpeg)

*docker images | grep project-flask* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.006.png)

**Levantar la infraestructura LOCAL (primera vez)** 

*cd infra docker-compose up -d* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.007.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.008.jpeg)

***Probamos el funcionamiento de la APP*** 

*Verificamos que todos los contenedores están funcionando* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.009.jpeg)

*La aplicación está funcionando* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.010.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.011.png)

**OBSERVABILIDAD Y MONITOREO** 

Se implementó monitoreo con Prometheus recolectando métricas de la aplicación Flask y del host mediante node-exporter. Grafana se utilizó para visualización y Prometheus Rules para alertamiento automático ante caídas del servicio y sobrecarga de recursos.

**Probamos Prometheus** *Verificamos  los targets* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.012.jpeg)

*Verificamos el funcionamiento de node-exporter* node\_cpu\_seconds\_total 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.013.jpeg)

*Verificamos que las métricas estén funcionando flask\_requests\_total* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.014.jpeg)

**Probamos Grafana** 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.015.jpeg)

Adicionamos a Prometheus como Data Source 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.016.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.017.jpeg)

Generamos un dashboard 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.018.jpeg)

**Verificamos alertas en Prometheus** 

Para esto se han creado 2 reglas en Prometheus 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.019.jpeg)

Verificamos que las reglas están funcionando 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.020.jpeg)

Simulamos la caída de la app *docker compose restart prometheus* 

*Verificamos que la alerta funciona* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.021.jpeg)

**Probamos Kibana** 

*Verificamos que elasticsearch esta funcionando* 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.022.jpeg)

*Creamos el DataView*
![](imagenes/kibana1.png)

*Verificamos que se estan generando logs*
![](imagenes/kibana2.png)

*Probamos Filtros (KQL)*
![](imagenes/kibana3.png)

*Creamos un dashboard*
![](imagenes/kibana4.png)

 

**SEGURIDAD EN DEVOPs** 

- Escanea contenedor y dependencias. 
- Bloquea despliegues por vulnerabilidades críticas o altas. 
- Genera reportes descargables. 
- Incorpora medidas básicas de hardening. 
- puertos mínimos expuestos. 
- Docker daemon configurado para ejecutar contenedores con privilegios mínimos. 

Se integró Trivy en el pipeline CI/CD para realizar escaneos automáticos de vulnerabilidades en imágenes de contenedores y CVE (Common Vulnerabilities and Exposures), bloqueando el despliegue en caso de detección de vulnerabilidades críticas, aplicando el principio de *shift-left security*. 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.023.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.024.jpeg)

Resultado de la ejecucion de la acción 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.025.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.026.jpeg)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.027.jpeg)

**Hardening (construir imagenes)** 

Medidas de hardening aplicadas (para defender) 

| Medida  | Justificación |
| ------------- | ------------- |
| Imagen slim  | Reduce superficie de ataque  |
| Usuario no root  | Evita escalada de privilegios  |
| --no-cache-dir  | Reduce residuos y CVEs  |
| Un solo proceso  | Menos vectores de ataque  |
| Separación de redes Docker  | Aislamiento lógico  |


![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.030.jpeg)

**Hardening en docker-compose** 

Se aplicaron restricciones de privilegios a nivel de contenedor para reforzar la seguridad en tiempo de ejecución. 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.031.png)

**Operaciones en producción**  

Balanceador de carga local (nginx) y múltiples instancias de la aplicación para pruebas de escalabilidad. Además se implemento mecanismos para gestionar fallos y caídas, incluyendo reinicios automáticos y verificación del estado de los servicios. 

**Múltiples instancias + balanceo de carga** 

- 2 contenedores Flask y un Nginx balanceando tráfico local. 

**Gestión de fallos** 

- restart: always y healthchecks automáticos. 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.032.png)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.033.png)

Contenedor nginx 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.034.png)

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.035.jpeg)

Balanceo de carga funcionando 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.036.png)

Paramos el contenedor app 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.037.png)

Pero el servicio sigue funcionando 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.038.png)

Después de unos segundos el contenedor se reinicia y vuelve a funcionar 

![](imagenes/Aspose.Words.f245f879-0bdc-47b8-ba9a-7962230a9cdc.039.png)
