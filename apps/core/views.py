from django.contrib.auth.decorators import login_required
from django.shortcuts import render


PROJECTS = [
    {
        "slug": "ai-powered-job-portal",
        "title": "AI-Powered Job Portal",
        "category": "Full Stack",
        "summary": "A recruitment platform with smart candidate ranking and analytics.",
        "tags": ["Django", "PostgreSQL", "Redis", "Docker"],
    },
    {
        "slug": "realtime-dashboard",
        "title": "Realtime Business Dashboard",
        "category": "Data Engineering",
        "summary": "Operational metrics dashboard with near-realtime insights.",
        "tags": ["Django", "REST", "Celery", "Chart.js"],
    },
    {
        "slug": "ecommerce-platform",
        "title": "Scalable Ecommerce Platform",
        "category": "Enterprise",
        "summary": "Modular ecommerce stack with strong SEO and security controls.",
        "tags": ["Django", "JWT", "Nginx", "CI/CD"],
    },
]

BLOGS = [
    {
        "slug": "django-architecture-patterns",
        "title": "Django Architecture Patterns for Scale",
        "excerpt": "A practical breakdown of service boundaries and app modularity.",
        "date": "2026-02-20",
    },
    {
        "slug": "improving-web-performance",
        "title": "Improving Web Performance in Django Apps",
        "excerpt": "Frontend and backend tactics that reduce latency in production.",
        "date": "2026-02-13",
    },
    {
        "slug": "hardening-django-security",
        "title": "Hardening Django Security in Production",
        "excerpt": "From headers and CSP to auth flow and deployment controls.",
        "date": "2026-02-07",
    },
]

SERVICES = [
    {"name": "Full-Stack Development", "desc": "Production-grade web platforms with Django."},
    {"name": "API Engineering", "desc": "Secure REST APIs with versioning and token auth."},
    {"name": "Performance Optimization", "desc": "Caching, profiling, and frontend speed tuning."},
    {"name": "DevOps & Deployment", "desc": "Dockerized CI/CD and cloud-ready architecture."},
]


def home(request):
    context = {
        "site_title": "Emran Hossen | Django Full-Stack Developer",
        "projects": PROJECTS[:3],
        "blogs": BLOGS[:3],
        "services": SERVICES,
    }
    return render(request, "core/home.html", context)


def about(request):
    return render(request, "core/about.html", {"site_title": "About | Emran Hossen"})


def projects(request):
    return render(
        request,
        "core/projects.html",
        {"site_title": "Projects | Emran Hossen", "projects": PROJECTS},
    )


def project_detail(request, slug):
    project = next((item for item in PROJECTS if item["slug"] == slug), None)
    return render(
        request,
        "core/project_detail.html",
        {"site_title": "Project Details | Emran Hossen", "project": project},
    )


def blog_list(request):
    return render(
        request,
        "core/blog_list.html",
        {"site_title": "Blog | Emran Hossen", "blogs": BLOGS},
    )


def blog_detail(request, slug):
    blog = next((item for item in BLOGS if item["slug"] == slug), None)
    return render(
        request,
        "core/blog_detail.html",
        {"site_title": "Blog Details | Emran Hossen", "blog": blog},
    )


def services(request):
    return render(
        request,
        "core/services.html",
        {"site_title": "Services | Emran Hossen", "services": SERVICES},
    )


def contact(request):
    return render(request, "core/contact.html", {"site_title": "Contact | Emran Hossen"})


@login_required
def dashboard(request):
    return render(request, "core/dashboard.html", {"site_title": "Dashboard | Emran Hossen"})
