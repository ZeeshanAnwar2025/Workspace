import json

data = {
    "web_app": ["frontend", "backend", "shared_utils", "cycle_a"],
    "frontend": ["react", "webpack", "shared_utils", "ui_lib"],
    "backend": ["fastapi", "postgres_driver", "shared_utils", "cache_service"],
    "react": ["javascript", "dom_api", "state_manager", "virtual_dom"],
    "webpack": ["javascript", "css_loader", "babel", "asset_manager"],
    "fastapi": ["python", "uvicorn", "pydantic", "auth_middleware"],
    "postgres_driver": ["python", "libpq", "ssl_lib", "connection_pool"],
    "shared_utils": ["logger", "config_parser", "crypto_utils", "metrics"],
    "ui_lib": ["react", "css_loader", "icons"],    
    "icons": ["svg_parser", "javascript"],
    "svg_parser": ["xml_parser"],
    "xml_parser": [],
    "virtual_dom": ["javascript", "dom_api"],
    "asset_manager": ["file_reader", "image_optimizer"],
    "file_reader": [],
    "image_optimizer": ["javascript"],
    "cache_service": ["redis_client", "memory_cache"],
    "redis_client": ["socket_lib", "serializer"],
    "socket_lib": [],
    "serializer": ["json_lib"],
    "json_lib": [],
    "memory_cache": [],
    "auth_middleware": ["jwt_lib", "session_store"],
    "jwt_lib": ["crypto_utils"],
    "session_store": ["redis_client", "memory_cache"],
    "connection_pool": ["semaphore", "queue_lib"],
    "semaphore": [],
    "queue_lib": [],
    "javascript": [],
    "dom_api": [],
    "state_manager": ["immutable_js", "event_bus"],
    "immutable_js": [],
    "event_bus": [],
    "css_loader": ["css_parser", "postcss"],
    "css_parser": [],
    "postcss": ["javascript"],
    "babel": ["javascript", "babel_core", "plugin_system"],
    "babel_core": [],
    "plugin_system": [],
    "python": [],
    "uvicorn": ["asyncio", "http_parser"],
    "asyncio": [],
    "http_parser": [],
    "pydantic": ["python"],
    "libpq": ["openssl", "kerberos"],
    "openssl": [],
    "kerberos": [],
    "ssl_lib": ["openssl", "cert_store"],
    "cert_store": [],
    "logger": ["file_writer", "formatter"],
    "file_writer": [],
    "formatter": ["json_lib"],
    "config_parser": ["yaml_parser", "env_loader"],
    "yaml_parser": [],
    "env_loader": [],
    "crypto_utils": ["openssl", "random_gen"],
    "random_gen": [],
    "metrics": ["statsd_client", "prometheus_client"],
    "statsd_client": ["socket_lib"],
    "prometheus_client": ["http_client"],
    "http_client": ["socket_lib", "tls_lib"],
    "tls_lib": ["openssl"],
    

}
# def build_tree(data,parent):
#     tree=[]
#     if parent not in data:
#         return "Not Found"
#     else:
#         children = data[parent]
#         for child in children:
#             A={"Programming":child,
#                "Children": build_tree(data,child)}
#             tree.append(A)
#         return tree
# print(build_tree(data,"web_app"))

# def build_tree(data,parent):
#     tree=[]
#     if parent not in data:
#         return "Not Found"
#     else:
#         children = data[parent]
#         for child in children:
#             print(f"{parent}:[{children}]")
#             parent=child
#             build_tree(data,child)
# print(build_tree(data,"web_app"))

def build_json(data, parent,depth, breaking_at, spacer):
  dict_data:list=[]
  
  
  if parent in data:
    depth+=1
    spacer=spacer+"_"*depth
    children = data[parent]
    for child in children:
    
      prog_data={
          "language":child,
          "child depth":depth,
          spacer:build_json(data,child,depth, breaking_at,spacer)
          
      }
      dict_data.append(prog_data)
    if depth==breaking_at:
      return []
    return dict_data

depth=0
breaking_at=5
parent="web_app"
spacer="|_"
print("parent:",parent)
print(build_json(data,parent,depth, breaking_at,spacer))