# 🔐 HTTP vs HTTPS – Encryption Demonstration

A practical Network Security project demonstrating the differences between **HTTP (Hypertext Transfer Protocol)** and **HTTPS (Hypertext Transfer Protocol Secure)** through a Python-based web application, TLS encryption, and real-time network packet analysis using Wireshark.

The project illustrates how sensitive information is transmitted over an unencrypted HTTP connection compared to an encrypted HTTPS connection, allowing users to observe the security differences at the packet level.

---

## 📌 Project Overview

HTTP and HTTPS are fundamental protocols used for communication between web browsers and web servers. However, they differ significantly in how they protect transmitted information.

This project implements two local web servers:

- **HTTP Server:** Transmits information without encryption, allowing transmitted data to be inspected in plaintext.
- **HTTPS Server:** Uses TLS encryption to protect transmitted information from being directly readable during network packet inspection.

By submitting the same sample information through both protocols and capturing the network traffic with Wireshark, users can visually understand why HTTPS is essential for secure web communication.

## 🎯 Project Objectives

- Understand the fundamental differences between HTTP and HTTPS.
- Demonstrate plaintext data transmission over HTTP.
- Understand how TLS encryption protects HTTPS communication.
- Generate and configure RSA private keys and self-signed SSL/TLS certificates.
- Capture and analyze network traffic using Wireshark.
- Identify HTTP requests and HTTPS/TLS packets.
- Understand the importance of confidentiality in network communication.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python 3 | Backend implementation |
| Flask | Web application framework |
| Werkzeug | Local HTTP/HTTPS server |
| OpenSSL | RSA key and certificate generation |
| TLS / SSL | Secure communication |
| Wireshark | Network packet capture and analysis |
| HTML, CSS, JavaScript | Web interface |

## 📂 Project Structure

```text
HTTP-vs-HTTPS-Encryption-Demonstration/
│
├── app.py
├── http_simple_server.py
├── https_simple_server.py
├── requirements.txt
├── README.md
│
├── certificates/
│   ├── server.crt
│   └── server.key
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   └── index.html
│
├── server.crt
└── server.key
```

*Note: The static directory may contain additional assets. The root-level certificates are used by the standalone server scripts, while the `certificates/` directory is used by the main Flask application.*

## ⚙️ Requirements

Before running the project, make sure you have installed:

1. Python 3.10 or later
2. OpenSSL
3. Wireshark
4. Git (optional)
5. A web browser

The project can be executed on Windows, Linux, and macOS with the required dependencies installed.

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/GitZawad/HTTP-vs-HTTPS-Encryption-Demonstration.git
```

Navigate to the project directory:

```bash
cd HTTP-vs-HTTPS-Encryption-Demonstration
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

On Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

The required Python packages include Flask and Werkzeug.

## 🔑 SSL/TLS Certificate Configuration

The HTTPS server requires a private key and an SSL/TLS certificate.

If the certificate files are not already available, generate them using OpenSSL.

### Generate an RSA Private Key

```bash
openssl genpkey -algorithm RSA -out server.key
```

### Generate a Self-Signed Certificate

```bash
openssl req -new -x509 -key server.key -out server.crt -days 365 -subj "/CN=localhost"
```

Place the generated files in the `certificates/` directory for the main Flask application:

```text
certificates/
├── server.crt
└── server.key
```

**Important:** The certificate and private key must match. Keep the private key secure and never commit a real production private key to a public repository.

## ▶️ Running the Application

The main application runs both HTTP and HTTPS servers simultaneously.

Start the application:

```bash
python app.py
```

Once the application starts successfully, the servers will be available at:

| Protocol | URL | Port |
|---|---|---|
| HTTP | http://localhost:8080 | 8080 |
| HTTPS | https://localhost:8443 | 8443 |

Open either URL in your web browser to access the demonstration interface.

For HTTPS, your browser may display a security warning because the project uses a self-signed certificate. This is expected in a local educational environment.

## 🧪 Practical Demonstration

### Experiment 1: HTTP Communication

1. Start the application using `python app.py`.
2. Open Wireshark.
3. Select the loopback network interface.
4. Start capturing packets.
5. Open `http://localhost:8080`.
6. Submit the sample information through the application.
7. Apply the following Wireshark display filter:

```text
http
```

8. Inspect the captured HTTP packets.

**Expected Observation:**

The transmitted HTTP information can be inspected in plaintext through the packet details or packet bytes.

This demonstrates that HTTP does not provide encryption for transmitted application data.

### Experiment 2: HTTPS Communication

1. Keep the application running.
2. Continue capturing traffic in Wireshark.
3. Open `https://localhost:8443`.
4. Accept the local self-signed certificate warning if necessary.
5. Submit the same sample information.
6. Apply the following Wireshark display filter:

```text
tls
```

7. Inspect the captured TLS packets.

**Expected Observation:**

Wireshark can identify TLS communication and show handshake information and encrypted application data.

Unlike HTTP, the submitted application data cannot normally be read directly from the captured TLS packets.

## 📊 HTTP vs HTTPS Comparison

| Feature | HTTP | HTTPS |
|---|---|---|
| Encryption | No | Yes |
| Default Port | 80 | 443 |
| Security | Unencrypted communication | TLS-protected communication |
| Data Visibility | Readable plaintext | Encrypted application data |
| Confidentiality | Not provided by HTTP itself | Provided by TLS |
| Packet Analysis | Application data is visible | Application data is encrypted |

*Note: This project uses custom local ports (8080 and 8443) rather than the standard HTTP and HTTPS ports.*

## 🔍 Key Concepts Demonstrated

**1. Plaintext Transmission**

HTTP transmits application data without encryption. Anyone able to capture the relevant network traffic can potentially inspect the transmitted information.

**2. TLS Encryption**

HTTPS uses Transport Layer Security (TLS) to protect application data during transmission. TLS provides confidentiality and integrity and authenticates the server through its certificate.

**3. RSA Cryptography**

RSA is an asymmetric cryptographic algorithm used in this project to generate the private key and self-signed certificate. Modern TLS commonly uses RSA certificates for authentication rather than RSA key exchange.

**4. SSL/TLS Certificates**

A certificate associates a public key with an identity. This project uses a self-signed certificate for local testing and demonstration.

**5. Network Packet Analysis**

Wireshark allows users to capture, filter, and inspect network packets to observe the differences between unencrypted HTTP communication and TLS-protected HTTPS communication.

## ⚠️ Security Disclaimer

This project is developed strictly for educational and academic purposes.

- Do not submit real passwords or sensitive personal information.
- The self-signed certificate is intended only for local testing.
- The application is not designed for production deployment.
- The private key should never be exposed or shared.
- Only capture network traffic on systems and networks you own or have permission to analyze.

## 🎓 Academic Context

**Project:** HTTP vs HTTPS Encryption Demonstration  
**Course:** Network Security  
**University:** Zhengzhou University  
**Purpose:** Practical demonstration of network communication security, TLS encryption, and packet-level traffic analysis.

## 👨‍💻 Author

**Kazi Zawad Uddin**

- GitHub: [@GitZawad](https://github.com/GitZawad)
- Project Repository: [HTTP-vs-HTTPS-Encryption-Demonstration](https://github.com/GitZawad/HTTP-vs-HTTPS-Encryption-Demonstration)

---

⭐ If you find this project useful for learning networking and cybersecurity fundamentals, consider giving the repository a star.

**Built for learning. Demonstrated through real network traffic.**
