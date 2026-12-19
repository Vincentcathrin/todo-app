FROM python:latest
WORKDIR /app
COPY app.py . 
COPY templates ./templates 
RUN pip install flask 
ENTRYPOINT ["python"]
CMD ["app.py"]
