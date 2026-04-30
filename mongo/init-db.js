db = db.getSiblingDB('blog_db');

db.createCollection("posts", {
   validator: {
      $jsonSchema: {
         bsonType: "object",
         required: ["titre", "auteur", "vues"],
         properties: {
            titre: {
               bsonType: "string",
               description: "doit être une chaîne de caractères"
            },
            auteur: {
               bsonType: "string",
               description: "doit être une chaîne de caractères"
            },
            vues: {
               bsonType: "int",
               description: "doit être un entier"
            }
         }
      }
   }
});

db.posts.insertMany([
  { titre: "titre1", auteur: "Bob", vues: NumberInt(10) },
  { titre: "titre2", auteur: "Alice", vues: NumberInt(55) },
  { titre: "titre3", auteur: "Adame", vues: NumberInt(23) },
  { titre: "titre4", auteur: "Niba", vues: NumberInt(102) },
  { titre: "titre5", auteur: "Taki", vues: NumberInt(89) }
]);