"""
Configurações do Django para o projeto escola.

Gerado pelo comando 'django-admin startproject' usando o Django 4.2.18.

Para mais informações sobre este arquivo, veja
https://docs.djangoproject.com/en/4.2/topics/settings/

Para a lista completa de configurações e seus valores, veja
https://docs.djangoproject.com/en/4.2/ref/settings/
"""

from pathlib import Path
from django.contrib.messages import constants as message_constants

# Define os caminhos base do projeto, como BASE_DIR / 'subdiretório'.
# BASE_DIR é o diretório raiz do projeto, usado para construir caminhos relativos ao projeto.
BASE_DIR = Path(__file__).resolve().parent.parent

# Configurações rápidas para desenvolvimento - não adequadas para produção
# Veja https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/

# AVISO DE SEGURANÇA: mantenha a chave secreta usada em produção em segredo!
# SECRET_KEY é usada para assinaturas criptográficas e deve ser mantida confidencial.
SECRET_KEY = 'django-insecure-t=ljpk!hu1&$x6($ui_d1ar=ame_hs4*jnn1fvhz7eqi*yz$t%'

# AVISO DE SEGURANÇA: não execute com o debug ativado em produção!
# DEBUG determina se a aplicação está em modo de depuração. Deve ser False em produção.
DEBUG = True

# ALLOWED_HOSTS define uma lista de hosts/domínios que podem servir a aplicação.
ALLOWED_HOSTS = []


# Definição das aplicações

INSTALLED_APPS = [
    # Aplicações padrão do Django para funcionalidades principais.
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Aplicação personalizada para gerenciamento de contas de usuário.
    'contas',

    # Aplicação de terceiros para integração com o Bootstrap 5.
    'bootstrap5',
]

MIDDLEWARE = [
    # Middleware para melhorias de segurança.
    'django.middleware.security.SecurityMiddleware',

    # Middleware para gerenciamento de sessões de usuário.
    'django.contrib.sessions.middleware.SessionMiddleware',

    # Middleware para operações HTTP comuns.
    'django.middleware.common.CommonMiddleware',

    # Middleware para proteção contra Cross-Site Request Forgery.
    'django.middleware.csrf.CsrfViewMiddleware',

    # Middleware para autenticação de usuários.
    'django.contrib.auth.middleware.AuthenticationMiddleware',

    # Middleware para gerenciamento do framework de mensagens.
    'django.contrib.messages.middleware.MessageMiddleware',

    # Middleware para prevenção de ataques de clickjacking.
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ROOT_URLCONF especifica o módulo Python contendo a configuração de URLs.
ROOT_URLCONF = 'escola.urls'

TEMPLATES = [
    {
        # BACKEND especifica o mecanismo de template a ser usado.
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # DIRS lista os diretórios onde os templates estão armazenados.
        'DIRS': ['templates'],

        # APP_DIRS habilita a descoberta de templates dentro das aplicações instaladas.
        'APP_DIRS': True,

        # OPTIONS contém configurações adicionais para o mecanismo de template.
        'OPTIONS': {
            'context_processors': [
                # Adiciona contexto de depuração aos templates.
                'django.template.context_processors.debug',

                # Adiciona o objeto request aos templates.
                'django.template.context_processors.request',

                # Adiciona contexto de autenticação aos templates.
                'django.contrib.auth.context_processors.auth',

                # Adiciona contexto de mensagens aos templates.
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# LOGIN_URL especifica a URL para redirecionar usuários para login.
LOGIN_URL = 'login'

# LOGIN_REDIRECT_URL especifica a URL para redirecionar usuários após login bem-sucedido.
LOGIN_REDIRECT_URL = 'home'

# LOGOUT_REDIRECT_URL especifica a URL para redirecionar usuários após logout.
LOGOUT_REDIRECT_URL= 'login'

# WSGI_APPLICATION especifica o callable WSGI para o projeto.
WSGI_APPLICATION = 'escola.wsgi.application'


# Banco de Dados
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        # ENGINE especifica o backend do banco de dados a ser usado.
        'ENGINE': 'django.db.backends.sqlite3',

        # NAME especifica a localização do arquivo do banco de dados.
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Validação de Senhas
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        # Valida a similaridade entre atributos do usuário e a senha.
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Enforce um comprimento mínimo para a senha.
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # Impede o uso de senhas comuns.
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # Impede senhas compostas apenas por números.
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internacionalização
# https://docs.djangoproject.com/en/4.2/topics/i18n/

# LANGUAGE_CODE especifica o idioma padrão da aplicação.
LANGUAGE_CODE = 'pt-BR'

# TIME_ZONE especifica o fuso horário padrão da aplicação.
TIME_ZONE = 'America/Sao_Paulo'

# USE_I18N habilita o sistema de tradução do Django.
USE_I18N = True

# USE_TZ habilita datetimes com reconhecimento de fuso horário.
USE_TZ = True


# Arquivos estáticos (CSS, JavaScript, Imagens)
# https://docs.djangoproject.com/en/4.2/howto/static-files/

# STATIC_URL especifica a URL base para servir arquivos estáticos.
STATIC_URL = 'static/'

# STATICFILES_DIRS lista diretórios adicionais para arquivos estáticos.
STATICFILES_DIRS = [
    BASE_DIR / "static",
]

# Tipo padrão de chave primária
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

# DEFAULT_AUTO_FIELD especifica o tipo padrão para chaves primárias nos modelos.
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# MESSAGE_TAGS mapeia níveis de mensagens para classes CSS para estilização.
MESSAGE_TAGS = {
    message_constants.DEBUG: 'alert-info',
    message_constants.INFO: 'alert-info',
    message_constants.SUCCESS: 'alert-success',
    message_constants.WARNING: 'alert-warning',
    message_constants.ERROR: 'alert-danger',
}