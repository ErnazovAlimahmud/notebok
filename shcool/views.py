from django.http import HttpResponse
from .models import Student

def student_list(request):
    students = Student.objects.all()

    html = """
    <table border="1" cellpadding="5">
        <tr>
            <th>Ismi</th>
            <th>Yoshi</th>
            <th>Baho</th>
            <th>Izoh</th>
        </tr>
    """

    for s in students:
        izoh = "🏆 A'lochi" if s.grade >= 4.0 else "📚 Yaxshi o'qishi kerak"
        html += f"""
        <tr>
            <td>{s.full_name}</td>
            <td>{s.age}</td>
            <td>{s.grade}</td>
            <td>{izoh}</td>
        </tr>
        """

    html += "</table>"
    return HttpResponse(html)
