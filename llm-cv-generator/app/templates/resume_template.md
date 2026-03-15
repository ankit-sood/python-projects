# {{ name }}

Email: {{ email }}  
Phone: {{ phone }}

---

## Professional Summary
{{ summary }}

---

## Skills
{% for skill in skills %}
- {{ skill }}
{% endfor %}

---

## Experience
{% for exp in experience %}
### {{ exp.role }} — {{ exp.company }}
{{ exp.duration }}

{{ exp.description }}

{% endfor %}

---

## Education
{% for edu in education %}
**{{ edu.degree }}**  
{{ edu.institution }} ({{ edu.year }})

{% endfor %}

---

## Projects
{% for proj in projects %}
### {{ proj.name }}

{{ proj.description }}

Technologies: {{ proj.technologies }}

{% endfor %}