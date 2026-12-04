import base64, hashlib, json, logging, re, subprocess, threading, time
from collections import OrderedDict
from decimal import Decimal
from html import escape
from urllib.parse import parse_qs
from urllib.request import build_opener, ProxyHandler

RPC = 'http://127.0.0.1:31657'
BIN = '/opt/aurum-public-explorer/aurumd'
HOME = '/var/lib/aurum-public-explorer'
CHAIN = 'aurum-devnet-4'
CAP = 10**14
MAX_BYTES = 2 * 1024 * 1024
OPENER = build_opener(ProxyHandler({}))
CACHE = OrderedDict()
LOCK = threading.Lock()
LOG = logging.getLogger('aurum-explorer')

class Invalid(Exception): pass
class Unavailable(Exception): pass

def rpc(path):
    with OPENER.open(RPC + path, timeout=3) as response:
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES: raise Unavailable()
    obj = json.loads(data)
    if 'error' in obj: raise Unavailable()
    return obj['result']

def rest(path):
    with OPENER.open(
        'http://127.0.0.1:1317' + path,
        timeout=5
    ) as response:
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise Unavailable()
    return json.loads(data)

def e(x): return escape(str(x), quote=True)
def aur(n): return format(Decimal(int(n)) / Decimal(10**8), '.8f')
def card(k,v): return f'<section><small>{e(k)}</small><h2>{e(v)}</h2></section>'
def link(x): return f'<a href="/?q={e(x)}">{e(x)}</a>'
def row(k,v): return f'<section><small>{e(k)}</small><p>{e(v)}</p></section>'

def status():
    s = rpc('/status')
    if s['node_info']['network'] != CHAIN: raise Unavailable()
    return s['sync_info']

def dashboard():
    s = status(); h = int(s['latest_block_height']); earliest = int(s['earliest_block_height'])
    if h < 1: raise Unavailable()
    v = rpc(f'/validators?height={h}&per_page=100')
    supply = int(rest('/cosmos/bank/v1beta1/supply/by_denom?denom=uaur')['amount']['amount'])
    if not 0 <= supply <= CAP: raise Unavailable()
    blocks = rpc(f'/blockchain?minHeight={max(earliest,h-9)}&maxHeight={h}')['block_metas']
    peers = rpc('/net_info')['n_peers']
    total = sum(int(x['voting_power']) for x in v['validators'])
    out = '<div class="grid">' + ''.join(card(k,val) for k,val in [('Latest block',h),('Active validators',v['total']),('Total supply',aur(supply)+' AUR'),('Supply reduction vs genesis',aur(CAP-supply)+' AUR'),('RPC node connected peers',peers),('Node status','SYNCING' if s['catching_up'] else 'SYNCED')]) + '</div>'
    out += '<p class="muted">Data from AR-001. Supply and block height are recent snapshots, not necessarily from the same block. Supply reduction is not a separate audited burn counter.</p><h2>Validators</h2>'
    for x in v['validators']:
        power=int(x['voting_power']); share=power*100/total if total else 0
        out+=f'<section><small>{e(x["address"])}</small><h3>{share:.2f}% voting power</h3><progress value="{share}" max="100"></progress><p>Power: {power}</p></section>'
    out+='<h2>Latest blocks</h2><table><tr><th>Height</th><th>Time UTC</th><th>TX</th></tr>'
    for b in blocks:
        out+=f'<tr><td>{link(int(b["header"]["height"]))}</td><td>{e(b["header"]["time"][:19])}</td><td>{e(b["num_txs"])}</td></tr>'
    return out+'</table>'

def block_page(h):
    s=status()
    if not int(s['earliest_block_height']) <= h <= int(s['latest_block_height']): raise Invalid('Block unavailable at this height.')
    r=rpc(f'/block?height={h}'); b=r['block']; header=b['header']
    out=f'<h2>Block #{h}</h2>' + ''.join(row(k,v) for k,v in [('Block hash',r['block_id']['hash']),('Time',header['time']),('App hash',header['app_hash']),('Proposer',header['proposer_address'])])
    txs=b['data'].get('txs') or []
    return out+f'<h2>Transactions ({len(txs)})</h2>'+''.join('<section>'+link(hashlib.sha256(base64.b64decode(tx)).hexdigest().upper())+'</section>' for tx in txs)

def transaction_page(q):
    status(); tx=rest('/cosmos/tx/v1beta1/txs/' + q)['tx_response']
    if str(tx.get('txhash','')).upper()!=q: raise Unavailable()
    code=int(tx.get('code',-1)); h=int(tx['height'])
    out='<h2>Transaction</h2>'+row('Hash',q)+row('Result', 'CONFIRMED' if h>0 and code==0 else 'FAILED' if h>0 else 'NOT CONFIRMED')+row('Height',h)
    return out+'<pre>'+e(json.dumps(tx,indent=2,ensure_ascii=False))+'</pre>'

def address_page(q):
    status(); coin=rest('/cosmos/bank/v1beta1/balances/' + q + '/by_denom?denom=uaur').get('balance')
    if coin is not None and coin['denom']!='uaur': raise Unavailable()
    return '<h2>Address</h2>'+row('Account',q)+card('Liquid bank balance',aur(coin['amount'] if coin else 0)+' AUR')+'<p class="muted">Staked funds and rewards are not included. This is not a transaction history.</p>'

STYLE='''*{box-sizing:border-box}body{background:#101216;color:#eee;font:16px system-ui,sans-serif;max-width:1050px;margin:auto;padding:20px}h1,h2,h3,a{color:#d8b86b}header{border-bottom:1px solid #54472d;margin-bottom:20px}section{background:#1b1e25;border:1px solid #30343c;padding:16px;border-radius:10px;margin-bottom:10px;overflow-wrap:anywhere}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}small,.muted,footer{color:#aeb4c1}section h2{margin:10px 0;font-size:22px}form{display:flex;gap:8px;margin-bottom:20px}input{min-width:0;flex:1;background:#1b1e25;color:white;border:1px solid #555;border-radius:8px;padding:12px;font-size:16px}button{background:#d8b86b;color:#111;border:0;border-radius:8px;padding:12px;font-weight:bold}table{width:100%;border-collapse:collapse;font-size:14px}td,th{padding:10px 5px;border-bottom:1px solid #30343c;text-align:left}progress{width:100%;accent-color:#b69a59}pre{white-space:pre-wrap;overflow-wrap:anywhere}a{text-decoration:none}footer{margin-top:30px}@media(max-width:550px){body{padding:12px}.grid{gap:6px}section{padding:10px}section h2{font-size:17px}}'''

def page(content):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AURUM Explorer</title><style>'+STYLE+'</style></head><body><header><h1><a href="/">Au · AURUM</a></h1><p>Blockchain Explorer | DEVNET 4 — test coins only</p></header><form action="/" method="get"><input name="q" maxlength="64" aria-label="Block, transaction or address" placeholder="Block, TX hash or aur1 address"><button>Search</button></form>'+content+'<footer>AURUM Explorer v0.3 · Experimental network · Read only</footer></body></html>').encode('utf-8')

def render(q):
    if not q: return dashboard()
    if re.fullmatch(r'[0-9]{1,12}',q): return block_page(int(q))
    if re.fullmatch(r'[A-Fa-f0-9]{64}',q): return transaction_page(q.upper())
    if re.fullmatch(r'aur1[023456789acdefghjklmnpqrstuvwxyz]{38}',q): return address_page(q)
    raise Invalid('Enter a block height, transaction hash, or AURUM account address.')

def cached(q):
    now=time.monotonic()
    with LOCK:
        hit=CACHE.get(q)
        if hit and hit[0]>now:
            CACHE.move_to_end(q); return hit[1]
        CACHE.pop(q,None)
        data=page(render(q))
        if len(data)>MAX_BYTES: raise Unavailable()
        CACHE[q]=(time.monotonic()+(8 if not q else 15 if q.startswith('aur1') else 60),data)
        while len(CACHE)>32: CACHE.popitem(last=False)
        return data

def application(env,start_response):
    method=env.get('REQUEST_METHOD',''); path=env.get('PATH_INFO',''); query=env.get('QUERY_STRING',''); code='200 OK'
    try:
        if method not in ('GET','HEAD'):
            code='405 Method Not Allowed'; data=page('<p>Read-only explorer.</p>')
        elif path=='/healthz' and not query:
            data=b'OK\n'
        elif path!='/':
            code='404 Not Found'; data=page('<p>Page not found.</p>')
        elif len(query)>256:
            raise Invalid('Search too long.')
        else:
            params=parse_qs(query,keep_blank_values=True,max_num_fields=2)
            if set(params)-{'q','utm_source'} or len(params.get('q',[]))>1: raise Invalid('Invalid search.')
            data=cached(params.get('q',[''])[0].strip())
    except (Invalid,ValueError) as exc:
        code='400 Bad Request'; data=page('<p>'+e(str(exc) if isinstance(exc,Invalid) else 'Invalid search or data.')+'</p>')
    except Exception as exc:
        LOG.warning('Backend unavailable: %s',type(exc).__name__)
        code='503 Service Unavailable'; data=page('<p>Blockchain query unavailable. Try again later; a missing result does not prove a transaction failed.</p>')
    headers=[('Content-Type','text/plain; charset=utf-8' if path=='/healthz' and code=='200 OK' else 'text/html; charset=utf-8'),('Content-Length',str(len(data))),('Cache-Control','no-store'),('X-Content-Type-Options','nosniff'),('Referrer-Policy','no-referrer'),('X-Frame-Options','DENY'),('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")]
    if code.startswith('405'): headers.append(('Allow','GET, HEAD'))
    start_response(code,headers)
    return [b'' if method=='HEAD' else data]
