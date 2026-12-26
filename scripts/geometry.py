"""Shared geometry and STEP export. All dimensions are in mm."""

from pathlib import Path

from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
from OCP.IFSelect import IFSelect_RetDone
from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDocStd import TDocStd_Document
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS
from OCP.XCAFDoc import XCAFDoc_ColorSurf, XCAFDoc_DocumentTool

MODELS = Path(__file__).resolve().parents[1] / "kicad" / "Module.3dshapes"


def box(x1, x2, y1, y2, z1, z2):
    return BRepPrimAPI_MakeBox(gp_Pnt(x1, y1, z1), gp_Pnt(x2, y2, z2)).Shape()


def block(width, depth, z1, z2, x=0, y=0):
    """A box centered on (x, y)."""
    return box(x - width / 2, x + width / 2, y - depth / 2, y + depth / 2, z1, z2)


def disc(radius, z1, z2, x=0, y=0):
    axis = gp_Ax2(gp_Pnt(x, y, z1), gp_Dir(0, 0, 1))
    return BRepPrimAPI_MakeCylinder(axis, radius, z2 - z1).Shape()


def join(a, b):
    op = BRepAlgoAPI_Fuse(a, b)
    op.SimplifyResult()
    return op.Shape()


def cut(a, b):
    return BRepAlgoAPI_Cut(a, b).Shape()


def fillet(solid, radius, pick):
    """Round the straight edges for which pick(start, end) is true."""
    op = BRepFilletAPI_MakeFillet(solid)
    edges = TopExp_Explorer(solid, TopAbs_EDGE)
    seen = []
    while edges.More():
        edge = TopoDS.Edge(edges.Current())
        edges.Next()
        if any(edge.IsSame(other) for other in seen):
            continue
        seen.append(edge)
        curve = BRepAdaptor_Curve(edge)
        a = curve.Value(curve.FirstParameter())
        b = curve.Value(curve.LastParameter())
        if pick(a, b):
            op.Add(radius, edge)
    return op.Shape()


def vertical(a, b):
    return abs(a.X() - b.X()) < 1e-6 and abs(a.Y() - b.Y()) < 1e-6


def at_height(z):
    return lambda a, b: abs(a.Z() - z) < 1e-6 and abs(b.Z() - z) < 1e-6


def write_assembly(path, parts):
    """Write colored STEP parts, given as (name, solid, sRGB color)."""
    doc = TDocStd_Document(TCollection_ExtendedString("BinXCAF"))
    shapes = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    colors = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    assembly = shapes.NewShape()
    TDataStd_Name.Set_s(assembly, TCollection_ExtendedString(path.stem))
    for name, solid, rgb in parts:
        if not BRepCheck_Analyzer(solid).IsValid():
            raise ValueError(f"Invalid geometry for {name}")
        label = shapes.AddShape(solid, False)
        TDataStd_Name.Set_s(label, TCollection_ExtendedString(name))
        colors.SetColor(
            label, Quantity_Color(*rgb, Quantity_TOC_sRGB), XCAFDoc_ColorSurf
        )
        instance = shapes.AddComponent(assembly, label, TopLoc_Location())
        TDataStd_Name.Set_s(instance, TCollection_ExtendedString(name))
    shapes.UpdateAssemblies()
    writer = STEPCAFControl_Writer()
    path.parent.mkdir(parents=True, exist_ok=True)
    if not writer.Transfer(doc) or writer.Write(str(path)) != IFSelect_RetDone:
        raise OSError(f"Failed to export {path}")
    print(path.name)
