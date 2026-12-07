import Quartz
let a = CommandLine.arguments
let doc = CGPDFDocument(URL(fileURLWithPath: a[1]) as CFURL)!
for i in 1...doc.numberOfPages {
  let pg = doc.page(at: i)!; let r = pg.getBoxRect(.mediaBox); let s: CGFloat = 1.5
  let ctx = CGContext(data: nil, width: Int(r.width*s), height: Int(r.height*s), bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
  ctx.setFillColor(CGColor(red:1,green:1,blue:1,alpha:1)); ctx.fill(CGRect(x:0,y:0,width:r.width*s,height:r.height*s))
  ctx.scaleBy(x: s, y: s); ctx.drawPDFPage(pg)
  let img = ctx.makeImage()!
  let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: "\(a[2])/slide-\(String(format:"%02d",i)).png") as CFURL, "public.png" as CFString, 1, nil)!
  CGImageDestinationAddImage(dest, img, nil); CGImageDestinationFinalize(dest)
}
