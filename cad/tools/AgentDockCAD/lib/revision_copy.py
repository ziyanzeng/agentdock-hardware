"""Start from one current assembly and replace geometry without embedding old versions."""
from pathlib import Path
import hashlib
import json
import adsk.fusion as fusion


def check_current_only(root, allowed_hidden):
    """Named space reservations may be hidden; superseded solids may not."""
    bad = []
    for occurrence in root.allOccurrences:
        if occurrence.fullPathName.split('+')[0].rsplit(':', 1)[0] in allowed_hidden:
            continue
        if not occurrence.isVisible:
            bad.append(occurrence.fullPathName)
        else:
            bad.extend(occurrence.fullPathName + '/' + body.name
                       for body in list(occurrence.bRepBodies)+list(occurrence.meshBodies) if not body.isVisible)
    bad.extend(body.name for body in list(root.bRepBodies)+list(root.meshBodies) if not body.isVisible)
    assert not bad, 'Unregistered hidden geometry: ' + repr(bad[:20])
    return {'pass': True, 'allowed_hidden': sorted(allowed_hidden)}


def begin_revision(ns, revision, target):
    """Import a separate copy of the current native, check cloud drift, and name it."""
    cad, app = ns['CAD'], ns['A'].APP
    ns['load']('cloud_sync').close_launcher(app)
    current = json.loads((cad/'registry/current-design.json').read_text())
    source = cad/current['assembly_native']
    output = (cad/target).resolve()
    assert output.is_relative_to(cad.resolve()) and output.suffix == '.f3d'
    assert not output.exists() and output != source.resolve()
    assert revision != current['revision']
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest == current['assembly_sha256']
    mapped = json.loads((cad/'registry/fusion-cloud-map.json').read_text())['files'][current['assembly_native']]
    cloud = app.data.findFileById(mapped['file_id'])
    assert mapped['sha256'] == digest and cloud.isComplete
    assert cloud.latestVersion.versionNumber == mapped['version'], 'Preserve newer cloud edits first'
    assert app.importManager.importToNewDocument(app.importManager.createFusionArchiveImportOptions(str(source)))
    ns['C'].activate()
    app.activeDocument.name = output.stem
    ns['A'].ROOT.attributes.add('AgentDock', 'revision', revision)
    ns['A'].ROOT.attributes.add('AgentDock', 'parent_sha256', digest)
    check_current_only(ns['A'].ROOT, current.get('allowed_hidden_references', []))
    return {'parent': current['assembly_native'], 'parent_sha256': digest,
            'revision': revision, 'target': str(output.relative_to(cad)),
            'allowed_hidden': current.get('allowed_hidden_references', [])}


def replace_body_in_place(body, replacement):
    """Replacement is in component-local coordinates; keep the component and identity."""
    assert body.assemblyContext is None, 'Pass nativeObject, not an assembly proxy'
    assert replacement.isTransient and replacement.isSolid
    component = body.parentComponent
    assert component.parentDesign.designType == fusion.DesignTypes.DirectDesignType
    count = component.bRepBodies.count
    name, appearance = body.name, body.appearance
    new = component.bRepBodies.add(replacement)
    assert new
    try:
        new.appearance = appearance
        assert body.deleteMe()
    except Exception:
        new.deleteMe()
        raise
    new.name = name
    assert component.bRepBodies.count == count
    return new


def finish_revision(ns, transaction):
    """Export once after the caller's mechanical checks; cloud sync is a separate step."""
    check_current_only(ns['A'].ROOT, transaction['allowed_hidden'])
    target = ns['CAD']/transaction['target']
    assert not target.exists()
    target.parent.mkdir(parents=True, exist_ok=True)
    export = ns['A'].DESIGN.exportManager
    assert export.execute(export.createFusionArchiveExportOptions(str(target)))
    return dict(transaction, sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                bytes=target.stat().st_size)


def mesh_inventory(root):
    """Compare imported reference meshes as geometry, not only their object count."""
    result=[]
    pairs=[(o.fullPathName,b) for o in root.allOccurrences for b in o.meshBodies]
    pairs += [('',b) for b in root.meshBodies]
    for path,body in pairs:
        data=body.mesh
        payload={'coordinates_cm':[round(v,7) for v in data.nodeCoordinatesAsDouble],
                 'triangles':list(data.triangleNodeIndices),
                 'quads':list(data.quadNodeIndices) if data.quadCount else [],
                 'polygons':list(data.polygonNodeIndices) if data.polygonCount else [],
                 'polygon_sizes':list(data.nodeCountPerPolygon) if data.polygonCount else []}
        result.append({'path':path,'name':body.name,'visible':body.isVisible,
                       'closed':body.isClosed,'oriented':body.isOriented,
                       'nodes':data.nodeCount,'triangles':data.triangleCount,
                       'geometry_sha256':hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()})
    return sorted(result,key=lambda x:(x['path'],x['name']))
