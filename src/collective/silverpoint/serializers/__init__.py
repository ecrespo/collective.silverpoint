"""PLC-REQ-008: a Chart is serialised by plone.restapi with its spec, so that a Volto
site draws it
(volto-silverpoint) or a search index reads it."""

from plone.restapi.interfaces import ISerializeToJson
from plone.restapi.serializer.dxcontent import SerializeToJson
from zope.component import adapter
from zope.interface import Interface
from zope.interface import implementer

import silverpoint
from collective.silverpoint.content.chart import IChart, spec_of


@implementer(ISerializeToJson)
@adapter(IChart, Interface)
class ChartSerializer(SerializeToJson):
    def __call__(self, version=None, include_items=True):
        result = super().__call__(version=version, include_items=include_items)
        try:
            result["silverpoint_spec"] = spec_of(self.context)
        except (silverpoint.SpecError, ValueError) as error:
            result["silverpoint_spec"] = None
            result["silverpoint_error"] = str(error)
        return result
