const http = require('http');

const port = process.env.PORT || 3000;

const server = http.createServer((req, res) => {
  res.statusCode = 200;
  res.setHeader('Content-Type', 'application/json');
  res.end(JSON.stringify({ 
    status: 'ok', 
    message: 'Hello from Node.js service!' 
  }));
});

server.listen(port, '0.0.0.0', () => {
  console.log(`Node.js server running on port ${port}`);
});