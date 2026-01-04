
# 📡 API Documentation

This API provides structured data for the showcase website. It follows RESTful principles, returning JSON responses and using standard HTTP status codes.

This document outlines the endpoints, authentication requirements, and data structures for the API.

---

## Authentication
The API uses Token-based authentication.

* **Header:** `Authorization: <your_token>`
* **Default Policy:**
    * `GET` and `HEAD` requests are **Public**.
    * `POST`, `PUT`, `PATCH`, and `DELETE` requests require **Authentication**.
* **Exceptions:**
    * `POST /api/messages/`: **Public** (allows anonymous contact submissions).
    * `GET /api/messages/`: **Authenticated** (protects private inbox data).

---

### Profile

View and manage the profile information. Note that only one profile can exist at any times, and it can be created or deleted using the API.

| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/profile/` | No | View public profile details. |
| **PUT** | `/api/profile/` | **Yes** | Update entire profile. |
| **PATCH** | `/api/profile/` | **Yes** | Update specific fields. |

**Example GET Response:**
```json
{
    "texts": [
        {
            "key": "TAGLINE",
            "content_es": "Desarrollador de software",
            "content_en": "Software developer",
            "content_eu": "Software programatzaile",
            "home_page": true,
            "profile_page": true,
            "priority": 1
        },
        {
            "key": "BIO",
            "content_es": "<p class = 'bold'>¡Hola! ¡Soy Iñigo!</p>",
            "content_en": "<p class = 'bold'>Hi! I'm Iñigo!</p>",
            "content_eu": "<p class = 'bold'>Kaixo! Iñigo naiz!</p>",
            "home_page": true,
            "profile_page": true,
            "priority": 2
        }
    ],
    "images": [
        {
            "id": 1,
            "name_es": "Iñigo Valentin",
            "name_en": "Iñigo Valentin",
            "name_eu": "Iñigo Valentin",
            "image": "https://inigovalentin.com/media/images/profile/ivalentin.jpg",
            "priority": 1
        }
    ],
    "socials": [
        {
            "id": 1,
            "name_es": "Telegram",
            "name_en": "Telegram",
            "name_eu": "Telegram",
            "description_es": "Contáctame en Telegram.",
            "description_en": "Contact me on Telegram.",
            "description_eu": "Bidalu mezu bat Telegramen.",
            "icon": "https://inigovalentin.com/media/media/icons/social/telegram.svg",
            "url": "https://telegram.me/InigoValentin",
            "priority": 1
        },
        {
            "id": 2,
            "name_es": "Github",
            "name_en": "Github",
            "name_eu": "Github",
            "description_es": "Visita mi perfil en GitLab.",
            "description_en": "Check out my GitHub profile.",
            "description_eu": "Begiratu nire GitHub profila.",
            "icon": "https://inigovalentin.com/media/media/icons/social/github.svg",
            "url": "https://github.com/InigoValentin",
            "priority": 2
        }
    ],
    "first_name": "Iñigo",
    "last_name": "Valentin",
    "display_name": "Iñigo Valentin"
}
```

### Projects
Manage and view project data.

| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/projects/` | No | List all projects. |
| **POST** | `/api/projects/` | **Yes** | Create a new project. |
| **GET** | `/api/projects/<id_or_permalink>/` | No | Retrieve project details. |
| **PUT** | `/api/projects/<id_or_permalink>/` | **Yes** | Replace project data. |
| **PATCH** | `/api/projects/<id_or_permalink>/` | **Yes** | Partial project update. |
| **DELETE** | `/api/projects/<id_or_permalink>/` | **Yes** | Remove a project. |

**Example Detailed GET Response:**
```json
{
    "id": 1,
    "images": [
        {
            "id": 1,
            "name": "3D ikuspegia.",
            "name_es": "Visor 3D.",
            "name_en": "3D view.",
            "name_eu": "3D ikuspegia.",
            "description": "Kolore anitzeko eredua ObJS-n.",
            "description_es": "Modelo multicolor en ObJS.",
            "description_en": "Multicolor model in ObJS.",
            "description_eu": "Kolore anitzeko eredua ObJS-n.",
            "image": "https://inigovalentin.com/media/images/project/objs/objs.png",
            "priority": 1,
            "project": 1
        },
        {
            "id": 2,
            "name": "3D konplexuko modeloa.",
            "name_es": "Modelo 3D complejo.",
            "name_en": "Complex 3D model.",
            "name_eu": "3D konplexuko modeloa.",
            "description": "Erpin eta aurpegi kopuru handiagoko eredu errealistago bat erakusten.",
            "description_es": "Mostrando un modelo más realista, con un alto numero de vértices y caras.",
            "description_en": "Showing a more realistic model, with a high number of vertices and faces.",
            "description_eu": "Erpin eta aurpegi kopuru handiagoko eredu errealistago bat erakusten.",
            "image": "https://inigovalentin.com/media/images/project/objs/objs-plane.png",
            "priority": 4,
            "project": 1
        }
    ],
    "urls": [
        {
            "id": 1,
            "name": "Live demo",
            "name_es": "Live demo",
            "name_en": "Live demo",
            "name_eu": "Live demo",
            "icon": "https://inigovalentin.com/media/icons/social/web.svg",
            "url": "https://objs.inigovalentin.com/",
            "description": "Demo proiektuaren web orrian.",
            "description_es": "Demo en la página web del proyecto.",
            "description_en": "Demo on the project's web page.",
            "description_eu": "Demo proiektuaren web orrian.",
            "priority": 3,
            "project": 1
        },
        {
            "id": 2,
            "name": "Iturburu-kodea",
            "name_es": "Código fuente",
            "name_en": "Source code",
            "name_eu": "Iturburu-kodea",
            "icon": "https://inigovalentin.com/media/icons/social/github.svg",
            "url": "https://github.com/InigoValentin/ObJS",
            "description": "Iturburu-kodea Github-en.",
            "description_es": "Código fuente en Github.",
            "description_en": "Source code on Github.",
            "description_eu": "Iturburu-kodea Github-en.",
            "priority": 6,
            "project": 1
        }
    ],
    "tags": [
        {
            "id": 1,
            "name": "JavaScript",
            "name_es": "JavaScript",
            "name_en": "JavaScript",
            "name_eu": "JavaScript",
            "description": null,
            "description_es": null,
            "description_en": null,
            "description_eu": null,
            "icon": "https://inigovalentin.com/media/icons/tag/js.png"
        },
        {
            "id": 2,
            "name": "HTML5",
            "name_es": "HTML5",
            "name_en": "HTML5",
            "name_eu": "HTML5",
            "description": null,
            "description_es": null,
            "description_en": null,
            "description_eu": null,
            "icon": "https://inigovalentin.com/media/icons/tag/html5.png"
        }
    ],
    "license": {
        "id": 1,
        "name": "GPLv3",
        "name_es": "GPLv3",
        "name_en": "GPLv3",
        "name_eu": "GPLv3",
        "description": "Softwarea kopiatu, banatu eta aldatu dezakezu, baldin eta aldaketak/datak iturburu-fitxategietan jarraitzen badituzu. GPL lizentziadun kodea (konpiladorearen bidez) barne hartzen duen edozein aldaketa edo softwarea GPL lizentziapean eskuragarri jarri behar da, eraikitzeko eta instalatzeko argibideekin batera.",
        "description_es": "Puedes copiar, distribuir y modificar el software siempre que registres los cambios y las fechas en los archivos fuente. Cualquier modificación o software que incluya (mediante compilador) código con licencia GPL también debe estar disponible bajo la misma licencia GPL, junto con las instrucciones de compilación e instalación.",
        "description_en": "You may copy, distribute and modify the software as long as you track changes/dates in source files. Any modifications to or software including (via compiler) GPL-licensed code must also be made available under the GPL along with build & install instructions.",
        "description_eu": "Softwarea kopiatu, banatu eta aldatu dezakezu, baldin eta aldaketak/datak iturburu-fitxategietan jarraitzen badituzu. GPL lizentziadun kodea (konpiladorearen bidez) barne hartzen duen edozein aldaketa edo softwarea GPL lizentziapean eskuragarri jarri behar da, eraikitzeko eta instalatzeko argibideekin batera.",
        "icon": "https://inigovalentin.com/media/icons/license/GPLV3.svg",
        "url": "https://www.gnu.org/licenses/gpl-3.0.en.html"
    },
    "permalink": "objs",
    "name": "ObJS",
    "name_es": "ObJS",
    "name_en": "ObJS",
    "name_eu": "ObJS",
    "header": "JavaScripten idatzitako HTML5erako 3D Wavefront obj fitxategi ikuslea.",
    "header_es": "Visor 3D de archivos Wavefront obj para HTML5 en JavaScript.",
    "header_en": "A 3D Wavefront obj file viewer for HTML5 written in JavaScript.",
    "header_eu": "JavaScripten idatzitako HTML5erako 3D Wavefront obj fitxategi ikuslea.",
    "description": "JavaScripten idatzitako HTML5erako 3D Wavefront obj fitxategi ikuslea.",
    "description_es": "Visor 3D de archivos Wavefront obj para HTML5 en JavaScript.",
    "description_en": "A 3D Wavefront obj file viewer for HTML5 written in JavaScript.",
    "description_eu": "JavaScripten idatzitako HTML5erako 3D Wavefront obj fitxategi ikuslea.",
    "comment": "<p>Nire lehen proiektuetako bat, <a href = 'https://www.blender.org/' target = '_blank'>Blender</a> erabiltzen eta 3D ereduak erabiltzen ikasi nuen garaikoa.</p><p>Trigonometria besterik gabe, eta kanpoko liburutegirik gabe, 3D ereduak irudika ditzake, eta oinarrizko kontrol batzuk ditu mugitu, biratu, zooma... egiteko.</p><p>Prototipo mugatu samarra da: ez ditu argi iturririk edo itzalgailurik sartzen, baina koloreak, materialak eta gardentasunak erabil ditzake.</p>",
    "comment_es": "<p>Uno de mis primeros proyectos, de cuando aprendí a usar <a href = 'https://www.blender.org/' target = '_blank'>Blender</a> y a usar modelos 3D.</p><p>Sin usar ninguna librería externa, solo con mucha trigonometría, es capaz de representar modelos tridimensionales, con unos controles básicos para moverlos, rotarlos... </p><p>Es un prototipo limitado, no incluye fuentes de luz ni sombras, aunque es capaz de representar materiales y transparencias.</p>",
    "comment_en": "<p>One of my first projects, from the time when I learned to use <a href = 'https://www.blender.org/' target = '_blank'>Blender</a> and to use 3D models.</p><p>With nothing but good-old trigonometry, it can represent 3D models, and it has some basic controls to move, rotate, zoom... </p><p>It's a somewhat limited prototype: it doesn't include light sources or shaderes, but it can use colours, materials and transparencies.</p>",
    "comment_eu": "<p>Nire lehen proiektuetako bat, <a href = 'https://www.blender.org/' target = '_blank'>Blender</a> erabiltzen eta 3D ereduak erabiltzen ikasi nuen garaikoa.</p><p>Trigonometria besterik gabe, eta kanpoko liburutegirik gabe, 3D ereduak irudika ditzake, eta oinarrizko kontrol batzuk ditu mugitu, biratu, zooma... egiteko.</p><p>Prototipo mugatu samarra da: ez ditu argi iturririk edo itzalgailurik sartzen, baina koloreak, materialak eta gardentasunak erabil ditzake.</p>",
    "icon": "https://inigovalentin.com/media/icons/project/objs.png",
    "priority": 12
}
```

---

## Project Tags
A helper endpoint to retrieve all available technology tags.

| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/tags/` | No | List tags. |
| **POST** | `/api/tags/` | **Yes** | Create tag. |
| **GET** | `/api/tags/<id>/` | No | Retrieve tag details. |
| **PUT/PATCH** | `/api/tags/<id>/` | **Yes** | Update tag. |
| **DELETE** | `/api/tags/<id>/` | **Yes** | Delete tag. |

**Example GET Response:**
```json
[
    {
        "id": 1,
        "name": "JavaScript",
        "name_es": "JavaScript",
        "name_en": "JavaScript",
        "name_eu": "JavaScript",
        "description": null,
        "description_es": null,
        "description_en": null,
        "description_eu": null,
        "icon": "https://inigovalentin.com/media/icons/tag/js.png"
    },
    {
        "id": 2,
        "name": "HTML5",
        "name_es": "HTML5",
        "name_en": "HTML5",
        "name_eu": "HTML5",
        "description": null,
        "description_es": null,
        "description_en": null,
        "description_eu": null,
        "icon": "https://inigovalentin.com/media/icons/tag/html5.png"
    },
    {
        "id": 3,
        "name": "Angular",
        "name_es": "Angular",
        "name_en": "Angular",
        "name_eu": "Angular",
        "description": null,
        "description_es": null,
        "description_en": null,
        "description_eu": null,
        "icon": "https://inigovalentin.com/media/icons/tag/angular.png"
    }
]
```

---

## Project Licenses
A helper endpoint to retrieve all available project licenses.

| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/licenses/` | No | List licenses. |
| **POST** | `/api/licenses/` | **Yes** | Create licenses. |
| **GET** | `/api/licenses/<id>/` | No | Retrieve license details. |
| **PUT/PATCH** | `/api/licenses/<id>/` | **Yes** | Update license. |
| **DELETE** | `/api/licenses/<id>/` | **Yes** | Delete license. |

**Example GET Response:**
```json
[
    {
        "id": 1,
        "name": "GPLv3",
        "name_es": "GPLv3",
        "name_en": "GPLv3",
        "name_eu": "GPLv3",
        "description": "Softwarea kopiatu, banatu eta aldatu dezakezu, baldin eta aldaketak/datak iturburu-fitxategietan jarraitzen badituzu. GPL lizentziadun kodea (konpiladorearen bidez) barne hartzen duen edozein aldaketa edo softwarea GPL lizentziapean eskuragarri jarri behar da, eraikitzeko eta instalatzeko argibideekin batera.",
        "description_es": "Puedes copiar, distribuir y modificar el software siempre que registres los cambios y las fechas en los archivos fuente. Cualquier modificación o software que incluya (mediante compilador) código con licencia GPL también debe estar disponible bajo la misma licencia GPL, junto con las instrucciones de compilación e instalación.",
        "description_en": "You may copy, distribute and modify the software as long as you track changes/dates in source files. Any modifications to or software including (via compiler) GPL-licensed code must also be made available under the GPL along with build & install instructions.",
        "description_eu": "Softwarea kopiatu, banatu eta aldatu dezakezu, baldin eta aldaketak/datak iturburu-fitxategietan jarraitzen badituzu. GPL lizentziadun kodea (konpiladorearen bidez) barne hartzen duen edozein aldaketa edo softwarea GPL lizentziapean eskuragarri jarri behar da, eraikitzeko eta instalatzeko argibideekin batera.",
        "icon": "https://inigovalentin.com/media/icons/license/GPLV3.svg",
        "url": "https://www.gnu.org/licenses/gpl-3.0.en.html"
    }
]
```

---

## Messages
Handles incoming contact form submissions.


Used for contact forms and communication. Note the specific permission logic here.

| Method | Endpoint | Auth | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/messages/` | **Yes** | List all received messages. |
| **POST** | `/api/messages/` | **No** | Submit a new message (Public). |
| **GET** | `/api/messages/<id>/` | **Yes** | View message details. |
| **PUT** | `/api/messages/<id>/` | **Yes** | Update a message. |
| **PATCH** | `/api/messages/<id>/` | **Yes** | Partial message update. |
| **DELETE** | `/api/messages/<id>/` | **Yes** | Remove a message. |


---

## Status Codes

| Code | Meaning | Description |
| :--- | :--- | :--- |
| `200` | OK | Request succeeded. |
| `201` | Created | Resource created successfully. |
| `400` | Bad Request | Check your JSON syntax or missing fields. |
| `403` | Forbidden | You do not have permission to perform this action. |
| `404` | Not Found | The resource does not exist. |
| `500` | Server Error | Something went wrong on the server. |
