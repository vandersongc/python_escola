# UC3 — Django Escola

Projeto didático de Login no DJANGO: Admin, ORM, Models, Partials.

## Requisitos
- Python 3.11+
- venv
- pip

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
# acesse http://127.0.0.1:8000/admin/
```

## Explicação

Este projeto, chamado "Django Escola", é um exemplo prático para demonstrar como implementar um sistema de login utilizando o framework Django. Ele inclui funcionalidades como autenticação de usuários, gerenciamento de sessões, e uso de templates para renderização de páginas dinâmicas.

### Sessões no Django

No Django, uma sessão é uma forma de armazenar informações específicas do usuário no servidor, que podem ser acessadas em várias requisições. Isso é útil para manter o estado do usuário, como dados de autenticação ou preferências, enquanto ele navega pelo site.

#### Como as sessões funcionam no Django:
1. **Identificador de Sessão**: Quando um usuário acessa o site, o Django cria um identificador único para a sessão. Esse identificador é armazenado no navegador do usuário como um cookie chamado `sessionid`.

2. **Armazenamento no Servidor**: As informações da sessão são armazenadas no lado do servidor. Por padrão, o Django utiliza o banco de dados para armazenar esses dados, mas também é possível configurar outros backends, como cache ou arquivos.

3. **Validade da Sessão**: O identificador de sessão no cookie é enviado ao servidor em cada requisição subsequente. O servidor usa esse identificador para recuperar os dados da sessão associados ao usuário.

4. **Segurança**: O Django utiliza cookies seguros para evitar que os dados da sessão sejam acessados ou modificados por terceiros. Além disso, é possível configurar o tempo de expiração da sessão para aumentar a segurança.

#### Como isso funciona no navegador:
- Quando o usuário faz login, o Django cria um cookie chamado `sessionid` no navegador. Esse cookie contém apenas o identificador da sessão, e não os dados em si.
- A cada requisição subsequente, o navegador envia o cookie `sessionid` ao servidor.
- O servidor usa o identificador no cookie para localizar os dados da sessão armazenados e fornecer as informações necessárias para a resposta.

#### Configurações de Sessão no Django:
No arquivo `settings.py`, é possível configurar o comportamento das sessões. Algumas opções importantes incluem:
- `SESSION_ENGINE`: Define o backend de armazenamento da sessão (por exemplo, banco de dados, cache, arquivos).
- `SESSION_COOKIE_AGE`: Define o tempo de vida do cookie de sessão, em segundos.
- `SESSION_EXPIRE_AT_BROWSER_CLOSE`: Se `True`, a sessão expira quando o navegador é fechado.
- `SESSION_COOKIE_SECURE`: Se `True`, o cookie de sessão será enviado apenas em conexões HTTPS.

#### Exemplo no Projeto:
No projeto "Django Escola", a funcionalidade de contagem de visitas na view `home` utiliza sessões. O número de visitas é armazenado na sessão do usuário e incrementado a cada acesso:
```python
visitas = request.session.get('visitas', 0) + 1
request.session['visitas'] = visitas
```
Neste exemplo:
- `request.session.get('visitas', 0)`: Obtém o valor atual da chave `visitas` na sessão, ou `0` se não existir.
- `request.session['visitas'] = visitas`: Atualiza o valor da chave `visitas` na sessão.

Essa abordagem demonstra como o Django facilita o gerenciamento de estado do usuário de forma segura e eficiente.