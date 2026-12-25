\# Tomato Live – Architecture



\## 1. Project Overview

Tomato Live is an Order Dispatch and Live Tracking Backend built using Python, FastAPI, and PostgreSQL.



\## 2. Technology Stack

\- Python

\- FastAPI

\- PostgreSQL

\- SQLAlchemy

\- JWT Authentication

\- Pytest

\- Render



\## 3. Architecture Diagram



Client / Swagger UI

&#x20;       |

&#x20;       v

FastAPI Backend

&#x20;       |

&#x20;       v

API Routers

&#x20;       |

&#x20;       v

Services

&#x20;       |

&#x20;       v

SQLAlchemy ORM

&#x20;       |

&#x20;       v

PostgreSQL Database



\## 4. Data Model

\- User: Stores user details, email, password hash, and role.

\- Order: Stores customer, restaurant, amount, delivery address, and status.

\- Tracking: Stores rider location information.



\## 5. Design Trade-offs

\- FastAPI supports fast API development.

\- PostgreSQL provides relational data storage.

\- JWT provides stateless authentication.

\- Tracking APIs are implemented; continuous GPS streaming is not implemented.



\## 6. Testing

Automated tests are implemented using Pytest.

