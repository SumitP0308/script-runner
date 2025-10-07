# 🚀 Script Runner Web Application

A comprehensive web application for executing PowerShell and Python scripts with administrative controls and user management.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-v3.0.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### For Administrators
- **Script Management**: Add, edit, and delete PowerShell and Python scripts
- **Execution Node Configuration**: Configure different execution environments
- **User Management**: Built-in admin account with full system access
- **Complete Execution History**: View all executions across all users

### For Users
- **Script Execution**: Execute available scripts with real-time output
- **Execution History**: View personal execution history and results
- **Live Output Monitoring**: Real-time status updates during script execution

## System Requirements

- Python 3.7 or higher
- Windows PowerShell (for PowerShell script execution)
- No additional dependencies beyond Python

## 🚀 Quick Start

### Local Development
```bash
# 1. Clone the repository
git clone https://github.com/yourusername/script-runner.git
cd script-runner

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python app.py

# 4. Open browser to http://localhost:5000
# Login: admin / admin123
```

### Production Deployment
```bash
# Linux Server
sudo ./deploy_production.sh

# Windows Server (as Administrator)
deploy_windows.bat

# Docker
docker-compose up -d
```

## 📖 Documentation

- **[Deployment Guide](DEPLOYMENT_GUIDE.md)** - Complete server deployment instructions
- **[Hosting Guide](HOSTING_GUIDE.md)** - Hosting options and recommendations
- **[Project Summary](PROJECT_SUMMARY.md)** - Detailed project overview

## 🛠️ Technology Stack

- **Backend**: Python 3.8+, Flask 3.0.0
- **Database**: SQLite (file-based, no setup required)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Production**: Gunicorn, Nginx, Docker
- **Deployment**: Linux, Windows, Docker, Cloud platforms

## 📁 Project Structure

```
script-runner/
├── app.py                      # Development Flask app
├── app_production.py           # Production Flask app
├── requirements.txt            # Development dependencies
├── requirements_production.txt # Production dependencies
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── dashboard.html         # Main dashboard
│   ├── login.html             # Login page
│   └── ...                    # Other templates
├── example_scripts/           # Sample scripts
├── deploy_production.sh       # Linux deployment script
├── deploy_windows.bat         # Windows deployment script
├── Dockerfile                 # Docker container
├── docker-compose.yml         # Docker orchestration
├── nginx.conf                 # Nginx configuration
└── docs/                      # Documentation
```

## 🔐 Default Credentials

- **Username**: admin
- **Password**: admin123

> ⚠️ **Important**: Change the default password after first login!

## 🌟 Screenshots

### Dashboard
![Dashboard](docs/images/dashboard.png)

### Script Execution
![Script Execution](docs/images/execution.png)

### Admin Panel
![Admin Panel](docs/images/admin.png)

## 🚀 Deployment Options

| Platform | Complexity | Cost | Best For |
|----------|------------|------|----------|
| **Local Windows** | ⭐ | Free | Development, Small teams |
| **Linux VPS** | ⭐⭐ | $5-20/month | Production |
| **Docker** | ⭐⭐ | Variable | Scaling, DevOps |
| **Heroku** | ⭐ | $7/month | Quick deployment |
| **DigitalOcean** | ⭐⭐ | $6/month | Recommended |
| **AWS/Azure** | ⭐⭐⭐ | Variable | Enterprise |

## 📋 Requirements

1. **Clone or download the project:**
   ```powershell
   git clone <repository-url>
   cd Runner_Project
   ```

2. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```powershell
   python app.py
   ```

4. **Access the application:**
   Open your web browser and navigate to `http://localhost:5000`

## Default Login Credentials

- **Username:** admin
- **Password:** admin123

**Important:** Change the default admin password after first login by modifying the database or updating the application code.

## Application Structure

```
Runner_Project/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── script_runner.db      # SQLite database (auto-created)
├── temp_scripts/         # Temporary script files (auto-created)
└── templates/            # HTML templates
    ├── base.html
    ├── login.html
    ├── dashboard.html
    ├── scripts.html
    ├── add_script.html
    ├── edit_script.html
    ├── nodes.html
    ├── add_node.html
    ├── execute_script.html
    ├── history.html
    └── execution_details.html
```

## Usage Guide

### Adding Scripts (Admin Only)

1. Login as admin
2. Navigate to "Manage Scripts"
3. Click "Add New Script"
4. Fill in the script details:
   - **Name**: Descriptive name for the script
   - **Description**: Optional description
   - **Type**: Choose between Python or PowerShell
   - **Content**: Paste your script code

### Configuring Execution Nodes (Admin Only)

1. Navigate to "Execution Nodes"
2. Click "Add New Node"
3. Configure the node:
   - **Name**: Node identifier
   - **Description**: Optional description
   - **Type**: Currently supports Local execution

### Executing Scripts (All Users)

1. From the Dashboard, click "Execute" on any available script
2. Select an execution node
3. Click "Execute Script"
4. Monitor real-time output and status
5. View detailed results in the execution history

### Viewing Execution History

- **Users**: Can view their own execution history
- **Admins**: Can view all executions across all users

## Database Schema

The application uses SQLite with the following tables:

- **users**: User accounts and roles
- **scripts**: Script definitions and metadata
- **execution_nodes**: Available execution environments
- **execution_history**: Complete execution logs and results

## Security Features

- Session-based authentication
- Role-based access control (Admin/User)
- Script isolation through temporary files
- Input validation and error handling

## Script Examples

### Python Script Example
```python
import datetime
import sys

print("Hello from Python!")
print(f"Current time: {datetime.datetime.now()}")
print(f"Python version: {sys.version}")

# Example with user input
name = input("Enter your name: ") if len(sys.argv) == 1 else sys.argv[1]
print(f"Hello, {name}!")
```

### PowerShell Script Example
```powershell
Write-Host "Hello from PowerShell!"
Write-Host "Current time: $(Get-Date)"
Write-Host "PowerShell version: $($PSVersionTable.PSVersion)"

# Example with parameters
param(
    [string]$Name = "World"
)

Write-Host "Hello, $Name!"

# Get system information
Get-ComputerInfo | Select-Object WindowsProductName, TotalPhysicalMemory
```

## Troubleshooting

### Common Issues

1. **PowerShell Execution Policy Error**
   - The application automatically uses `-ExecutionPolicy Bypass` for PowerShell scripts
   - If issues persist, run: `Set-ExecutionPolicy RemoteSigned -CurrentUser`

2. **Python Path Issues**
   - Ensure Python is in your system PATH
   - The application uses the `python` command by default

3. **Database Issues**
   - Delete `script_runner.db` to reset the database
   - The application will recreate the database on next startup

4. **Port Already in Use**
   - Modify the port in `app.py`: `app.run(debug=True, host='0.0.0.0', port=5001)`

## Advanced Configuration

### Changing the Secret Key
Update the secret key in `app.py` for production use:
```python
app.secret_key = 'your-secure-secret-key-here'
```

### Adding Users
Currently, user management is handled through the database. You can add users by:
1. Using a database browser to edit `script_runner.db`
2. Adding user management functionality to the application

### Remote Execution Nodes
The current version supports local execution only. Future versions can be extended to support:
- Remote server execution via SSH/WinRM
- Docker container execution
- Kubernetes pod execution

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check the [docs](docs/) folder
- **Issues**: Open an issue on GitHub
- **Security**: Report security issues privately

## 🙏 Acknowledgments

- Flask framework for the web foundation
- SQLite for the lightweight database
- Bootstrap-inspired CSS for the UI

## 📊 Project Stats

- **Language**: Python
- **Framework**: Flask
- **Database**: SQLite
- **Templates**: 13 HTML files
- **Lines of Code**: 1000+
- **Deployment Options**: 6+

---

**⭐ If you find this project useful, please give it a star!**
