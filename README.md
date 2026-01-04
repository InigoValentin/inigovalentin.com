
# inigovalentin.com - Developer Showcase Website

## Table of Contents
* [Summary](#-summary)
* [Technologies](#️-technologies)
* [Setup](#️-setup)
    * [Prerequisites](#prerequisites)
    * [Installation](#installation)
    * [Running the Server](#running-the-server)
    * [Database & Migrations](#database--migrations)
* [REST API](#-rest-api)
* [Deployment](#-deployment)
* [License](#-license)
* [More documentation](#-more-documentation)

---

## Summary

This repository contains the complete source code for my personal website, where I showcase some of my projects as a software developer. It can be viewed live at [https://inigovalentin.com](https://inigovalentin.com).

The project is built on the Django framework and serves two main purposes:
1.  **Public website:** A display for my portfolio, bio, skills, and contact information.
2.  **REST API:** To provide and manage structured data about my projects and me via dedicated endpoints.

## Technologies

This project is built using these technologies:

* **Backend:** Python 3.x with Django 6.0
* **API:** Django REST Framework (DRF)
* **Database:** SQLite

## Setup

### Prerequisites

You need Python 3 installed on your system:

* **Python 3.x**
* **pip** (Python package installer)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/InigoValentin/inigovalentin.com
    cd inigovalentin.com/inigovalentin
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Linux / macOS
    python3 -m venv venv
    source venv/bin/activate

    # Windows
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Database & Migrations

1.  **Apply database migrations:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

    3.  **Generate initial data:**

    This step must be done once to configure your profile with some required fields.

    ```bash
    python manage.py shell < data/initial.py
    ```

2.  **Create a superuser (optional):**
    ```bash
    python manage.py createsuperuser
    ```

### Running the Server

Start the Django development server:

```bash
python manage.py runserver
```

## REST API

The website includes a REST API to retrieve data.

Some useful public endopoints include:

| Purpose | Endpoint | Method | Description |
| :--- | :--- | :--- | :--- |
| **User Info** | `/api/profile/` | `GET` |Retrieve profile information. |
| **Message** | `/api/message/` | `POST` |Send me a message. |
| **Project list** | `/api/projects/` | `GET` | List all software projects showcased. |
| **Project details** | `/api/projects/<id\|permalink>/` | `GET` | Details for a specific project. |

Many other endpoints exist for getting more detailed information about things like project images, tags... For more information about them, consult the documentation.

The API also allows authenticated request using API keys, which enables an administrator to manage all the content on the site.

---

## Deployment

These instructions assume the project is deployed on a standard VPS. Other options may require you to follow another process:

1.  Installing necessary system dependencies (Python, web server, WSGI server).
2.  Configuring the WSGI server (e.g., Gunicorn or uWSGI).
3.  Setting up the web server (e.g., Nginx or Apache) as a reverse proxy.
4.  Handling static and media files.

##  License

This project is licensed under the GPLv3. See the [`LICENSE`](LICENSE.txt) file for details.

---

## More documentation

* [`API Endpoints`](doc/API ENDPOINTS.md): API documentation.
* [`Localization`](doc/LOCALIZATION.md): Localization instructions.