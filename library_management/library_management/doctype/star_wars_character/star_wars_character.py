# Copyright (c) 2026, clark and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class StarWarsCharacter(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		birth_year: DF.Data | None
		character_id: DF.Int
		character_name: DF.Data
		height: DF.Data | None
		mass: DF.Data | None
	# end: auto-generated types

	pass
