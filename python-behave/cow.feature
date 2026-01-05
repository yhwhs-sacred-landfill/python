Feature: cow

  Scenario: run a simple cow
     Given we have cowsay installed
      When we call cowsay
      Then it should display an ascii cow
