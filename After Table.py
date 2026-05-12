var mysql = require("mysql");

var connection = mysql.createConnection({
    host:"remotemysql.com",
    user:"Rz8hqn1dK4",
    password:"nd0wKO3xeO",
    database: "Rz8hqn1dK4" 
});

connection.connect((err)=>{
    if(err) throw err
    console.log("connected");
    
    var sql = "ALTER TABLE Students ADD Student_Grade INT";
    connection.query(sql,function(err,result){
    if(err) throw err;
    console.log("Table Altered DB");
    });
});