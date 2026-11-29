#!/usr/bin/node

const request = require('request');

const movieId = process.argv[2];
const filmUrl = `https://swapi-api.hbtn.io/api/films/${movieId}/`;

function printCharacters (characters, index) {
  if (index >= characters.length) {
    return;
  }

  request(characters[index], function (error, response, body) {
    if (error || response.statusCode !== 200) {
      console.error('Error fetching character');
      return;
    }

    const character = JSON.parse(body);
    console.log(character.name);

    printCharacters(characters, index + 1);
  });
}

request(filmUrl, function (error, response, body) {
  if (error || response.statusCode !== 200) {
    console.error('Error fetching film');
    return;
  }

  const film = JSON.parse(body);
  printCharacters(film.characters, 0);
});
