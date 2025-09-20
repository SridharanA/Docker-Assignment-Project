FROM python:latest

RUN ["pip", "install", "numpy", "pandas", "matplotlib", "seaborn", "streamlit"]

WORKDIR /home/app/

COPY . .

EXPOSE 3000

ENTRYPOINT ["streamlit", "run"]

CMD ["app.py", "--server.port=3000"]