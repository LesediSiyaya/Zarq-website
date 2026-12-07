// Cloudflare Worker for zarq.co.za. Serves the built site from ./dist and sends every
// other address (www.zarq.co.za, zarq.sa-tech.workers.dev) to the main domain with a
// permanent redirect that keeps the path, so links and search rankings carry over.
// Plain http:// requests are sent to https:// the same way, so search engines only see one version.
// Keep CANONICAL_HOST in sync with SITE_URL in src/app/seo/site.ts.

const CANONICAL_HOST = 'zarq.co.za';
const LOCAL_HOSTS = new Set(['localhost', '127.0.0.1']);

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== CANONICAL_HOST && !LOCAL_HOSTS.has(url.hostname)) {
      url.protocol = 'https:';
      url.hostname = CANONICAL_HOST;
      url.port = '';
      return Response.redirect(url.toString(), 301);
    }
    if (url.protocol === 'http:' && !LOCAL_HOSTS.has(url.hostname)) {
      url.protocol = 'https:';
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname.startsWith('/social/') && url.pathname.endsWith('.mp4')) {
      return serveVideo(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};

// Videos in /social/ are fetched by scheduling tools (Buffer, Instagram), which check the
// file size with a HEAD request and download in byte ranges. Answer both properly.
async function serveVideo(request, env) {
  const asset = await env.ASSETS.fetch(new Request(request.url, { method: 'GET' }));
  if (!asset.ok) return asset;
  const body = await asset.arrayBuffer();
  const size = body.byteLength;
  const headers = new Headers({
    'Content-Type': 'video/mp4',
    'Accept-Ranges': 'bytes',
    'Cache-Control': 'public, max-age=3600',
  });
  const range = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('Range') || '');
  let start = 0;
  let end = size - 1;
  let status = 200;
  if (range && (range[1] || range[2])) {
    if (range[1]) {
      start = Number(range[1]);
      if (range[2]) end = Math.min(Number(range[2]), size - 1);
    } else {
      start = Math.max(size - Number(range[2]), 0);
    }
    if (start > end || start >= size) {
      headers.set('Content-Range', `bytes */${size}`);
      return new Response(null, { status: 416, headers });
    }
    status = 206;
    headers.set('Content-Range', `bytes ${start}-${end}/${size}`);
  }
  headers.set('Content-Length', String(end - start + 1));
  const payload = request.method === 'HEAD' ? null : body.slice(start, end + 1);
  return new Response(payload, { status, headers });
}
