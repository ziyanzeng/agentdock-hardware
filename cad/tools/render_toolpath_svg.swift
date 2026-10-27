import Foundation
import AppKit
class Drawing: NSObject, XMLParserDelegate {
 var context: CGContext!; var x=0.0; var y=0.0; var scale=1.0; var w=0;var h=0
 func parser(_ parser: XMLParser,didStartElement name:String, namespaceURI:String?, qualifiedName:String?,attributes a:[String:String]) {
  if name=="svg" {
   let v=a["viewBox"]!.split(separator:" ").map{Double($0)!};x=v[0];y=v[1];scale=min(1200/v[2],1000/v[3]);w=Int(v[2]*scale);h=Int(v[3]*scale)
   context=CGContext(data:nil,width:w,height:h,bitsPerComponent:8,bytesPerRow:w*4,space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
   context.setFillColor(CGColor(gray:1,alpha:1));context.fill(CGRect(x:0,y:0,width:w,height:h))
  }
  if name=="polyline" {
   let s=a["stroke"]!.dropFirst(); let n=UInt32(s,radix:16)!
   context.setStrokeColor(CGColor(red:Double((n>>16)&255)/255,green:Double((n>>8)&255)/255,blue:Double(n&255)/255,alpha:1)); context.setLineWidth(Double(a["stroke-width"]!)!*scale);context.setLineCap(.round);context.setLineJoin(.round)
   let pts=a["points"]!.split(separator:" ").map{pair -> CGPoint in let v=pair.split(separator:",").map{Double($0)!};return CGPoint(x:(v[0]-x)*scale,y:Double(h)-(v[1]-y)*scale)}
   context.addLines(between:pts);context.strokePath()
  }
 }
}
for path in CommandLine.arguments.dropFirst(){let d=Drawing();let p=XMLParser(contentsOf:URL(fileURLWithPath:path))!;p.delegate=d;guard p.parse() else{fatalError("parse")};let b=NSBitmapImageRep(cgImage:d.context.makeImage()!);try b.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:path.replacingOccurrences(of:".svg",with:".png")))}
