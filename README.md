# End-to-End Cloud Monitoring and Alerting System (AWS CloudWatch)

## 📘 Overview
This project demonstrates an end-to-end cloud monitoring and alerting setup using **AWS CloudWatch** for a Python Flask application deployed on an **EC2 instance**.  
It collects system metrics, application logs, and transaction data, visualizes them in dashboards, and triggers automated alerts via **SNS** when thresholds are breached.

---


### Components
- **Amazon EC2** — hosts the Flask application.
- **Amazon CloudWatch Agent** — collects system and log data.
- **CloudWatch Logs & Metrics** — central monitoring and data visualization.
- **CloudWatch Alarms** — detect anomalies or failures.
- **Amazon SNS** — sends real-time email alerts.

---

## ⚙️ Setup Steps
1. Launch an EC2 instance (Amazon Linux 2023).  
2. Install and run the Flask app (`app/app.py`).  
3. Install and configure the CloudWatch Agent using `cloudwatch/config.json`.  
4. Create metric filters for “Transaction success” and “Transaction failed”.  
5. Build a dashboard and alarms for:
   - High CPU usage (>80%)
   - Failed transactions
6. Configure SNS for email notifications.

---

## 💻 Flask Application
```python
@app.route("/transaction", methods=["POST"])
def transaction():
    data = request.json
    if not data or "amount" not in data:
        logging.error("Transaction failed: Missing amount")
        return {"status": "failed"}, 400
    logging.info(f"Transaction success: {data['amount']}")
    return {"status": "success"}, 200
```

---

## 📊 CloudWatch Configuration
See [cloudwatch/config.json](cloudwatch/config.json) for agent setup.  
Example dashboard and alarms:

| Metric | Type | Threshold | Action |
|---------|------|------------|--------|
| CPUUtilization | System Metric | >80% | Email Alert |
| FailedTransactions | Custom Metric | ≥1 | Email Alert |

---

## 📬 Testing
Run the following commands:

```bash
curl -X POST http://<EC2-IP>:5000/transaction -H "Content-Type: application/json" -d "{\"amount\":50}"
curl -X POST http://<EC2-IP>:5000/transaction -H "Content-Type: application/json" -d "{}"
```

---

## 📈 Results
- Logs and metrics appear in CloudWatch Log Groups and Dashboards.
- SNS email alert is sent for failed transactions or high CPU usage.
- Demonstrates practical, production-style monitoring.

---

## 🧰 Technologies Used
- AWS CloudWatch
- AWS EC2
- Amazon SNS
- Python Flask
- IAM Roles & Policies

---

## 🧑‍💻 Author
**Chirag**
