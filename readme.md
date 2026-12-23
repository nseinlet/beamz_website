# Extract messages for translation

```bash
python3 ../manage.py makemessages -e html,txt,py,js,xml --locale fr
```

settings.py:

```python
UNSUBSCRIBE_EMAIL = 'unsubscribe@mydomain.com'
```
