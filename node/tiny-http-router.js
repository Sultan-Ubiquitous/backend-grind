import http from 'http';
import {URL, URLSearchParams} from 'url';

const PORT = 8000;
const server = http.createServer((req, res) => {
    const {method, url} = req;
    const parsedUrl = new URL(url, `http://${req.headers.host}`);
    const pathName = parsedUrl.pathname;
    const queryParams = parsedUrl.searchParams;

    if(method === 'GET' && pathName === '/hello') {
        
        const name = queryParams.get('Name');

        res.writeHead(200, {'Content-Type': 'text/plain'});
        if(name){
            res.end(`Hello ${name}`);
        } else {
            res.end(`Hello Boi`);
        }
    } 

     else if(method === 'GET' && pathName === '/'){
        res.end(`Sup boi, go to ${parsedUrl}hello`);
    }
});

server.listen(PORT, ()=>{
    console.log(`Server is running on http://localhost:${PORT}/`);
});