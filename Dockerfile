FROM python:3.12
WORKDIR /app
COPY requirements.txt ./
RUN pip install --upgrade pip \
	&& pip config set global.index-url https://mirrors.aliyun.com/pypi/simple/ \
	&& pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5050
CMD ["python", "app.py"]
