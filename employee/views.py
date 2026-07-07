from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer

# Add Employee
@api_view(['POST'])
def add_employee(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Employee Added Successfully",
            "employee": serializer.data
        })
    return Response(serializer.errors)

# View Employees
@api_view(['GET'])
def get_employees(request):
    employees = Employee.objects.all()
    serializer = EmployeeSerializer(employees, many=True)
    return Response(serializer.data)

# Update Employee
@api_view(['PUT'])
def update_employee(request, id):
    employee = Employee.objects.get(id=id)
    serializer = EmployeeSerializer(employee, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Employee Updated Successfully",
            "employee": serializer.data
        })
    return Response(serializer.errors)

# Delete Employee
@api_view(['DELETE'])
def delete_employee(request, id):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return Response({
        "message": "Employee Deleted Successfully"
    })