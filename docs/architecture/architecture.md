# Architecture  

## Static View  
[Components Diagram](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/2e070fab6740471ad1b6b5d9d068aff35839d7d6/docs/architecture/static-view/ComponentDiagram.png)  
- High cohesion: Modules handle single responsibilities  
- Loose coupling: Message-based inter-component communication  

## Dynamic View  
[Sequence Diagram](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/2e070fab6740471ad1b6b5d9d068aff35839d7d6/docs/architecture/dynamic-view/SequenceDiagram.png)  
**Auth Flow Performance:** 320ms ±25ms in production  

## Deployment View  
[Deployment Diagram](https://gitlab.pg.innopolis.university/addonmine/LISA/-/blob/b9def859b2e8df7b38bd7eb5a81f41b3c4b33ee6/docs/architecture/deployment-view/deployment-diagram.png)  
 **Key deployment characteristics represented:**  

- Clear separation between:  
  - User-facing components  
  - Business logic  
  - Infrastructure components  
- Multiple agent nodes showing **horizontal scalability**  
- Communication protocols:  
  - HTTPS  
  - REST API  
  - JDBC  
  - gRPC  
  - SSH  

 **Monitoring coverage** across all critical components  
