from django.shortcuts import render
from django.http import HttpResponse

def home_view(request):
    return HttpResponse("""
    <html>
    <head>
        <title>Главная страница</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 40px; background-color: #e3f2fd; }
            h1 { color: #1565c0; }
            p { color: #1976d2; line-height: 1.6; }
            a { color: #1976d2; text-decoration: none; margin-right: 20px; }
            a:hover { text-decoration: underline; }
            .links { margin-top: 30px; }
        </style>
    </head>
    <body>
        <h1>Добро пожаловать!</h1>
        <p>Это главная страница Django проекта.</p>
        <div class="links">
            <a href="/data/">Страница данных</a>
            <a href="/test/">Тестовая страница</a>
            <a href="/admin/">Админ панель</a>
        </div>
    </body>
    </html>
    """)

def data_view(request):
    return HttpResponse("""
    <html>
    <head>
        <title>Data Page</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 40px; background-color: #f0f0f0; }
            h1 { color: #2c3e50; }
            p { color: #34495e; line-height: 1.6; }
        </style>
    </head>
    <body>
        <h1>Страница данных</h1>
        <p>Это страница с данными. Здесь может быть различная информация.</p>
        <p>Например: статистика, отчеты, аналитика и другие данные.</p>
    </body>
    </html>
    """)

def test_view(request):
    return HttpResponse("""
    <html>
    <head>
        <title>Test Page</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 40px; background-color: #e8f5e9; }
            h1 { color: #1b5e20; }
            p { color: #2e7d32; line-height: 1.6; }
        </style>
    </head>
    <body>
        <h1>Тестовая страница</h1>
        <p>Это тестовая страница. Она используется для проверки работы приложения.</p>
        <p>Здесь можно разместить тестовые данные или проверить функциональность.</p>
    </body>
    </html>
    """)
