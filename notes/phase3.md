using threads to make the server accepts client without waiting at first one
threads allow accept loop to stay free
blocking moved from main thread to worker threads
server can handle slow and fast clients together
used sleep to make client not to close connnection and check with other clients
