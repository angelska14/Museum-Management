
from resources.user import EmployeeSignInResource, EmployeeRegistryResource

routes = (
    (EmployeeRegistryResource, "/registry"),
    (EmployeeSignInResource, "/login"),
)