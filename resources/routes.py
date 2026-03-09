from resources.category import CategoryResource
from resources.item import ItemResource
from resources.user import EmployeeSignInResource, EmployeeRegistryResource

routes = (
    (EmployeeRegistryResource, "/registry"),
    (EmployeeSignInResource, "/login"),

   (ItemResource, "/items/<string:item_id>"),

   (CategoryResource, '/category/<string:category_id>')
)
