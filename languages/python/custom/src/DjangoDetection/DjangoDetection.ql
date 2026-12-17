/**
 * @name Django usage
 * @description Detects Python imports of Django and its submodules.
 * @kind problem
 * @problem.severity warning
 * @precision medium
 * @id py/maintainability/django-detection
 * @tags maintainability
 */

import python

from ImportingStmt stmt
where
  exists(ImportExpr imported |
    (
      imported = stmt.(Import).getASubExpression()
      or
      imported = stmt.(ImportStar).getModuleExpr()
    ) and
    not imported.isRelative() and
    (imported.getName() = "django" or imported.getName().matches("django.%"))
  )
select stmt, "Django import detected."
