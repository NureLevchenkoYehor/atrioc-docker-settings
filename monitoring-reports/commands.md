# Використані команди

```bash
locust -f locustfile.py --host=http://localhost:8080 --users 100 --spawn-rate 10 --run-time 3m --headless --html ./monitoring-reports/I-1_U-100_SR-10.html
```

```bash
locust -f locustfile.py --host=http://localhost:8080 --users 500 --spawn-rate 50 --run-time 3m --headless --html ./monitoring-reports/I-1_U-500_SR-50.html
```

```bash
locust -f locustfile.py --host=http://localhost:8080 --users 100 --spawn-rate 10 --run-time 3m --headless --html ./monitoring-reports/I-2_U-100_SR-10.html
```

```bash
locust -f locustfile.py --host=http://localhost:8080 --users 500 --spawn-rate 50 --run-time 3m --headless --html ./monitoring-reports/I-2_U-500_SR-50.html
```

```bash
docker stats --no-stream
```
